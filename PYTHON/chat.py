"""The trip helper: sends the visitor's question and the trip list to Google Gemini.
The GEMINI_API_KEY setting stays on the server."""

import json
import os
import urllib.request
from http.server import BaseHTTPRequestHandler
from pathlib import Path

CATALOG_TEXT = Path(__file__).with_name("catalog.json").read_text(encoding="utf-8")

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


def ask_gemini(messages):
    """Send the chat to Gemini and give back its answer as text."""
    # Gemini calls the website's replies "model" and wants the visitor to speak first.
    turns = []
    for message in messages[-8:]:
        role = "user" if message["role"] == "user" else "model"
        turns.append({"role": role, "parts": [{"text": message["text"][:500]}]})
    while turns[0]["role"] != "user":
        turns.pop(0)

    body = json.dumps({
        "system_instruction": {"parts": [{"text": PROMPT}]},
        "contents": turns,
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 2048},
    }).encode()
    address = "https://generativelanguage.googleapis.com/v1beta/models/" + os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite") + ":generateContent"
    request = urllib.request.Request(address, body, {
        "Content-Type": "application/json",
        "x-goog-api-key": os.environ["GEMINI_API_KEY"],
    })

    with urllib.request.urlopen(request, timeout=25) as reply:
        data = json.load(reply)

    # Gemini can split one answer into several parts. Join them all, or the reply is cut short.
    text = ""
    for part in data["candidates"][0]["content"]["parts"]:
        text += part.get("text", "")
    return text.strip()


class handler(BaseHTTPRequestHandler):  # Vercel looks for this name
    def do_POST(self):
        if not os.environ.get("GEMINI_API_KEY"):
            return self.send(503, {"error": "The trip helper is not set up yet."})
        try:
            size = int(self.headers["Content-Length"])
            messages = json.loads(self.rfile.read(size))["messages"]
            self.send(200, {"reply": ask_gemini(messages)})
        except Exception as error:
            print("Chat failed:", repr(error))
            self.send(502, {"error": "The trip helper could not answer. Try again."})

    def send(self, status, data):
        body = json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
