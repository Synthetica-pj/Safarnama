import json
import os
import urllib.request

from PYTHON.site_paths import PROJECT_FOLDER

CATALOG_TEXT = (PROJECT_FOLDER / "PYTHON" / "catalog.json").read_text(encoding="utf-8")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")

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


def answer(environ):
    try:
        size = int(environ.get("CONTENT_LENGTH") or "0")
        messages = json.loads(environ["wsgi.input"].read(size)).get("messages", [])
        if not messages:
            return 400, {"error": "Type a question and try again."}

        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            return 503, {"error": "The trip helper is not set up yet."}

        turns = [
            {"role": "user" if m["role"] == "user" else "model", "parts": [{"text": m["text"]}]}
            for m in messages
        ]

        body = json.dumps({
            "system_instruction": {"parts": [{"text": PROMPT}]},
            "contents": turns,
            "generationConfig": {"temperature": 0.4, "maxOutputTokens": 1024},
        }).encode()

        request = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
            body,
            {"Content-Type": "application/json", "x-goog-api-key": key},
        )

        with urllib.request.urlopen(request, timeout=25) as reply:
            text = json.load(reply)["candidates"][0]["content"]["parts"][0]["text"]

        return 200, {"reply": text.strip()}

    except Exception:
        return 502, {"error": "The trip helper could not answer. Try again."}
