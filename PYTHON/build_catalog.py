"""Write PYTHON/catalog.json, the package list the chat helper reads.

Run `python3 -m PYTHON.build_catalog` after you add or edit a package card
in catalog.html, then commit the new catalog.json.
"""

import json
import re
from html import unescape

from PYTHON.site_paths import HTML_PAGES, PROJECT_FOLDER

CATALOG_FILE = PROJECT_FOLDER / "PYTHON" / "catalog.json"


def build():
    source = (HTML_PAGES / "packages" / "catalog.html").read_text(encoding="utf-8")
    packages = []
    for card in re.findall(r'<article class="package-card"(.*?)</article>', source, re.S):
        data = dict(re.findall(r'data-([a-z-]+)="([^"]*)"', card.split(">")[0]))
        title = re.search(r"<h3><a href=\"[^\"]+\">(.*?)</a>", card, re.S).group(1)
        packages.append({
            "id": data["package-id"], "title": unescape(title), "country": data["country"],
            "days": int(data["days"]), "usd": float(data["land-usd"]), "tour": data["tour"],
            "group": data["group"], "budget": data["budget"], "theme": data["theme"],
            "pace": data["pace"],
        })
    CATALOG_FILE.write_text(json.dumps(packages, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {len(packages)} packages to {CATALOG_FILE}")


if __name__ == "__main__":
    build()
