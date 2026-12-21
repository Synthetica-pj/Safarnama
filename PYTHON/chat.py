"""The trip helper: sends the visitor's question and the trip list to Google Gemini.
The GEMINI_API_KEY setting stays on the server."""

import json
import os
import re
import time
import urllib.request
from http.server import BaseHTTPRequestHandler
from pathlib import Path

# The whole trip list is sent with every question, so there is nothing else to train or host.
CATALOG_TEXT = Path(__file__).with_name("catalog.json").read_text(encoding="utf-8")
REAL_LINKS = ["/", "/packages", "/consultancy", "/blogs"]
for package in json.loads(CATALOG_TEXT):
    REAL_LINKS.append("/packages/" + package["id"])

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
MAX_QUESTIONS_PER_MINUTE = 8
recent_questions = {}  # visitor address -> times of their last questions

PROMPT = f"""You are the trip helper on Safarnama, a travel planning website with 60 trip packages.
Answer only from the package list below. Never invent packages, prices or details.
Each package has: id, title, country, days, usd (estimated land cost per person in US dollars),
tour (Guided or Self-guided), group (who it suits: Solo, Friends, Group), budget (Low, Medium, High),
theme (Culture, Nature, Food), pace (Relaxed, Moderate, Adventurous).

PACKAGES: {CATALOG_TEXT}

LINKS (use markdown, relative links only):
- One package: [Title](/packages/ID), for example [Hunza Valley Classic](/packages/PK1)
- Several matches: link to the filter page, for example [Low budget trips in Japan](/packages?country=Japan&budget=Low)
  Filter names and values: country (a country from the list), tour=Guided|Self-guided, group=Solo|Friends|Group,
  days=short (up to 7 days)|medium (8 to 14)|long (15 or more), theme=Culture|Nature|Food,
  pace=Relaxed|Moderate|Adventurous, budget=Low|Medium|High. Repeat a name to allow more than one value.
- Custom plans or questions you cannot answer: [Plan with a consultant](/consultancy)

STYLE: friendly, plain words, under 120 words. Recommend at most 3 packages, each with its link, days and price.
If a request is vague, ask one short question. If it is not about travel or this website, say you can only help with Safarnama trips."""


def clean_links(text):
    """Keep a link only if it goes to a real page. Otherwise show just its words."""
    links = re.findall(r"\[([^\]]+)\]\(([^)\s]+)\)", text)
    for label, link in links:
        if link in REAL_LINKS or link.startswith("/packages?"):
            continue
        text = text.replace("[" + label + "](" + link + ")", label)
    return text


def clean_messages(raw_messages):
    """Keep the last 8 messages in the shape Gemini wants. The last one must be from the visitor."""
    if not isinstance(raw_messages, list):
        return []

    turns = []
    for item in raw_messages[-8:]:
        if not isinstance(item, dict):
            continue
        text = item.get("text")
        if not isinstance(text, str) or text.strip() == "":
            continue
        if item.get("role") == "user":
            role = "user"
        else:
            role = "model"
        turns.append({"role": role, "parts": [{"text": text[:500]}]})

    # Gemini needs the conversation to start with the visitor.
    while len(turns) > 0 and turns[0]["role"] != "user":
        turns.pop(0)
    if len(turns) == 0 or turns[-1]["role"] != "user":
        return []
    return turns


def asked_too_many(visitor):
    """True if this visitor has asked more than 8 questions in the last minute."""
    now = time.time()
    if len(recent_questions) > 1000:
        recent_questions.clear()

    times = []
    for moment in recent_questions.get(visitor, []):
        if now - moment < 60:
            times.append(moment)
    times.append(now)
    recent_questions[visitor] = times
    return len(times) > MAX_QUESTIONS_PER_MINUTE


def ask_gemini(key, turns):
    """Send the conversation to Gemini. Gives back (status, data)."""
    body = json.dumps({
        "system_instruction": {"parts": [{"text": PROMPT}]},
        "contents": turns,
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 2048},
    }).encode()
    web_address = "https://generativelanguage.googleapis.com/v1beta/models/" + MODEL + ":generateContent"
    request = urllib.request.Request(
        web_address, body, {"Content-Type": "application/json", "x-goog-api-key": key})

    try:
        with urllib.request.urlopen(request, timeout=25) as reply:
            answer_data = json.load(reply)
    except Exception as error:
        print("Gemini request failed:", repr(error))
        return 502, {"error": "The trip helper could not answer. Try again."}

    # Gemini can split one answer into several parts. Join them all, or the reply is cut short.
    text = ""
    try:
        for part in answer_data["candidates"][0]["content"]["parts"]:
            if not part.get("thought"):
                text += part.get("text", "")
    except (KeyError, IndexError):
        text = ""

    if text.strip() == "":
        print("Gemini gave no text:", answer_data)
        return 502, {"error": "The trip helper could not answer. Try again."}
    return 200, {"reply": clean_links(text.strip())}


class handler(BaseHTTPRequestHandler):  # Vercel looks for this name
    def do_POST(self):
        # Read the visitor's messages from the browser.
        try:
            size = int(self.headers.get("Content-Length") or 0)
            if size <= 0 or size > 20000:
                raise ValueError("bad size")
            turns = clean_messages(json.loads(self.rfile.read(size)).get("messages"))
        except (ValueError, AttributeError):
            turns = []
        if len(turns) == 0:
            return self.send(400, {"error": "Type a question and try again."})

        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            return self.send(503, {"error": "The trip helper is not set up yet."})

        # Find out who is asking, so one person cannot use up the free daily limit.
        visitor = self.headers.get("X-Forwarded-For", self.client_address[0]).split(",")[0].strip()
        if asked_too_many(visitor):
            return self.send(429, {"error": "That was a lot of questions. Wait a minute and ask again."})

        status, data = ask_gemini(key, turns)
        self.send(status, data)

    def send(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)
