"""Answer visitor questions about the packages with the free Gemini API.

The whole package list (PYTHON/catalog.json) is sent with every question, so
there is nothing else to train or host. The API key is read from the
GEMINI_API_KEY environment variable and is never sent to the browser.
"""

import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from urllib.parse import parse_qsl, urlencode, urlsplit

from PYTHON.site_paths import PROJECT_FOLDER

CATALOG_TEXT = (PROJECT_FOLDER / "PYTHON" / "catalog.json").read_text(encoding="utf-8")
PACKAGES = json.loads(CATALOG_TEXT)
PACKAGE_IDS = {package["id"] for package in PACKAGES}

# These are the filter words that /packages understands (see catalog.html).
FILTER_VALUES = {
    "country": {package["country"] for package in PACKAGES},
    "tour": {"Guided", "Self-guided"},
    "group": {"Solo", "Friends", "Group"},
    "days": {"short", "medium", "long"},
    "theme": {"Culture", "Nature", "Food"},
    "pace": {"Relaxed", "Moderate", "Adventurous"},
    "budget": {"Low", "Medium", "High"},
}
PAGES = {"/", "/consultancy", "/blogs"}

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
MAX_QUESTIONS_PER_MINUTE = 8
recent_questions = {}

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
    """Keep only links that really exist on the site, so visitors never land on a dead page."""
    def fix(match):
        label, url = match.groups()
        if not re.match(r"/(?!/)", url):
            return label
        parts = urlsplit(url)
        path = parts.path.rstrip("/") or "/"
        if path == "/packages":
            query = [(key, value) for key, value in parse_qsl(parts.query) if value in FILTER_VALUES.get(key, ())]
            return f"[{label}](/packages{'?' + urlencode(query) if query else ''})"
        if path in PAGES or (path.startswith("/packages/") and path.removeprefix("/packages/") in PACKAGE_IDS):
            return f"[{label}]({path})"
        return label
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", fix, text)


def clean_messages(raw):
    """Keep the last few plain-text turns, starting with the visitor and ending with the visitor."""
    if not isinstance(raw, list):
        return []
    turns = [
        {"role": "user" if item.get("role") == "user" else "model", "parts": [{"text": item["text"][:500]}]}
        for item in raw[-8:] if isinstance(item, dict) and isinstance(item.get("text"), str) and item["text"].strip()
    ]
    while turns and turns[0]["role"] != "user":
        turns.pop(0)
    return turns if turns and turns[-1]["role"] == "user" else []


def too_many_questions(visitor):
    now = time.time()
    if len(recent_questions) > 1000:
        recent_questions.clear()
    times = [moment for moment in recent_questions.get(visitor, []) if now - moment < 60]
    times.append(now)
    recent_questions[visitor] = times
    return len(times) > MAX_QUESTIONS_PER_MINUTE


def answer(environ):
    """Return (status, json_payload) for one POST to /api/chat."""
    try:
        size = int(environ.get("CONTENT_LENGTH") or "0")
        turns = clean_messages(json.loads(environ["wsgi.input"].read(size)).get("messages")) if 0 < size <= 20000 else []
    except (ValueError, AttributeError):
        turns = []
    if not turns:
        return 400, {"error": "Type a question and try again."}
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return 503, {"error": "The trip helper is not set up yet."}
    visitor = environ.get("HTTP_X_FORWARDED_FOR", environ.get("REMOTE_ADDR", "")).split(",")[0].strip()
    if too_many_questions(visitor):
        return 429, {"error": "That was a lot of questions. Wait a minute and ask again."}

    body = json.dumps({
        "system_instruction": {"parts": [{"text": PROMPT}]},
        "contents": turns,
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1024},
    }).encode()
    request = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        body, {"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with urllib.request.urlopen(request, timeout=25) as reply:
            text = json.load(reply)["candidates"][0]["content"]["parts"][0]["text"]
    except urllib.error.HTTPError as error:
        print(f"Gemini returned {error.code}: {error.read()[:300]!r}", file=sys.stderr)
        busy = error.code == 429
        return (429 if busy else 502), {"error": "The trip helper is busy. Try again in a minute." if busy
                                        else "The trip helper could not answer. Try again."}
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, ValueError) as error:
        print(f"Gemini request failed: {error!r}", file=sys.stderr)
        return 502, {"error": "The trip helper could not answer. Try again."}
    return 200, {"reply": clean_links(text.strip())}
