"""The trip helper: sends the visitor's question and the trip list to Google Gemini.
The GEMINI_API_KEY setting stays on the server."""

import json
import os
import re
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler
from pathlib import Path

CATALOG_TEXT = Path(__file__).with_name("catalog.json").read_text(encoding="utf-8")
PACKAGE_LINKS = {"/packages/" + package["id"] for package in json.loads(CATALOG_TEXT)}
OTHER_LINKS = {"/", "/packages", "/consultancy", "/blogs"}
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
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


def clean_link(match):
    """Keep a link only if the page exists. Otherwise keep just its words."""
    label, link = match.groups()
    if link in PACKAGE_LINKS or link in OTHER_LINKS or link.startswith("/packages?"):
        return match.group(0)
    return label


def ask_gemini(key, messages):
    turns = [{"role": "user" if m["role"] == "user" else "model",
              "parts": [{"text": m["text"][:500]}]} for m in messages[-8:]]
    while turns[0]["role"] != "user":  # Gemini wants the visitor to speak first
        turns.pop(0)
    body = {"system_instruction": {"parts": [{"text": PROMPT}]}, "contents": turns,
            "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1024}}
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    with urllib.request.urlopen(request, timeout=25) as reply:
        text = json.load(reply)["candidates"][0]["content"]["parts"][0]["text"]
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", clean_link, text.strip())


def too_many(visitor):
    """At most 8 questions a minute, so one person cannot use up the free limit."""
    now = time.time()
    times = [t for t in recent_questions.get(visitor, []) if now - t < 60] + [now]
    recent_questions[visitor] = times
    return len(times) > 8


class handler(BaseHTTPRequestHandler):  # Vercel looks for this name
    def do_POST(self):
        key = os.environ.get("GEMINI_API_KEY")
        visitor = self.headers.get("X-Forwarded-For", "").split(",")[0]
        if not key:
            return self.send(503, {"error": "The trip helper is not set up yet."})
        if too_many(visitor):
            return self.send(429, {"error": "Wait a minute and ask again."})
        try:
            size = min(int(self.headers.get("Content-Length", 0)), 20000)
            messages = json.loads(self.rfile.read(size))["messages"]
            self.send(200, {"reply": ask_gemini(key, messages)})
        except Exception as error:  # bad input, or Gemini failed
            print("Chat failed:", repr(error))
            self.send(502, {"error": "The trip helper could not answer. Try again."})

    def send(self, status, data):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
