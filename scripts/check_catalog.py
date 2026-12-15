"""Check package data, itinerary markup and local image files."""

import re
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalog import COUNTRIES, PACKAGES, PACKAGES_BY_ID, TOURS, country_packages, guide_cost, land_cost
from data.seed import BLOGS, COMMENTS, REVIEWS
from data.package_photos import PHOTOS
from settings import GUIDE_DAILY_USD
from views import package_page


def check_itinerary(package):
    package_id = package["id"]
    html = package_page(package, REVIEWS)
    stops = re.findall(r'<li id="(stop-[^"]+)">(.*?)</li>', html, re.S)
    assert len(stops) == len(package["route"]), package_id
    covered_days = set()
    inline_days = []
    for number, (stop_id, stop_html) in enumerate(stops, start=1):
        assert stop_id == f"stop-{package_id}-{number}", (package_id, number)
        description = re.search(r'<div class="stop-copy">\s*(.*?)\s*</div>', stop_html, re.S)
        assert description and description[1], (package_id, number)
        assert 'class="stop-confirmation"' in stop_html, (package_id, number)
        next_link = f'href="#stop-{package_id}-{number + 1}"'
        assert (next_link in stop_html) == (number < len(stops)), (package_id, number)
        assert 'class="caption"' in stop_html and '<a href="https://' in stop_html, (package_id, number)
        stop_days = re.search(r'class="stop-day"><strong>Days? (\d+)(?:–(\d+))?</strong>', stop_html)
        assert stop_days, (package_id, number)
        first = int(stop_days[1])
        last = int(stop_days[2] or first)
        assert 1 <= first <= last <= package["days"], (package_id, number)
        if package["country"] == "Pakistan" and first != last:
            described_days = re.findall(r"<p><strong>Day (\d+)</strong>\.", description[1])
            assert [int(day) for day in described_days] == list(range(first, last + 1)), (package_id, number)
        covered_days.update(range(first, last + 1))
        inline_days.extend(int(day) for day in re.findall(r"<p><strong>Day (\d+)</strong>\.", stop_html))
    expected = range(1, package["days"] + 1)
    if package["country"] == "Pakistan":
        assert covered_days.union(inline_days) == set(expected), package_id
    else:
        assert inline_days == list(expected), package_id
    map_url = f'/assets/images/route-maps/{package_id.lower()}.png?v=geo-1'
    assert f'<img src="{map_url}"' in html and f'href="{map_url}"' in html, package_id


def main():
    assert len(COUNTRIES) == 10, "Expected ten countries"
    assert len(PACKAGES) == len(PACKAGES_BY_ID) == 60, "Expected 60 distinct package IDs"
    assert len(BLOGS) == 6
    review_counts = Counter(review["id"] for review in REVIEWS)
    assert all(2 <= review_counts[package_id] <= 10 for package_id in PACKAGES_BY_ID)
    assert len(set(review_counts.values())) > 1
    assert all(review.get("from_profile") for review in REVIEWS)
    blog_ids = {blog["id"] for blog in BLOGS}
    assert len(blog_ids) == len(BLOGS), "Expected distinct blog IDs"
    assert all(review["id"] in PACKAGES_BY_ID for review in REVIEWS), "Review points to a missing package"
    assert all(comment["id"] in blog_ids for comment in COMMENTS), "Comment points to a missing blog"
    comment_counts = Counter(comment["id"] for comment in COMMENTS)
    assert all(2 <= comment_counts[story_id] <= 10 for story_id in blog_ids)
    assert len(set(comment_counts.values())) > 1
    assert all(comment.get("from_profile") for comment in COMMENTS)
    project = Path(__file__).resolve().parents[1]
    itineraries = (project / "templates" / "itineraries").glob("*.html")
    assert {path.stem.upper() for path in itineraries} == PACKAGES_BY_ID.keys()
    articles = list((project / "templates" / "articles").glob("article-*.html"))
    assert {article.stem.removeprefix("article-") for article in articles} == blog_ids
    for article in articles:
        text = re.sub(r"<[^>]+>", " ", article.read_text(encoding="utf-8"))
        assert len(text.split()) > 300, f"Short article: {article.name}"
    public = project / "public"
    for photo_url in {url for url, _alt in PHOTOS.values()}:
        assert (public / photo_url.lstrip("/")).is_file(), f"Missing photo: {photo_url}"
    for package_id in PACKAGES_BY_ID:
        route_map = public / "assets" / "images" / "route-maps" / f"{package_id.lower()}.png"
        assert route_map.is_file(), f"Missing route map: {route_map.name}"
    for country in COUNTRIES:
        packages = country_packages(country)
        assert Counter(package["tier"] for package in packages) == {"Low": 2, "Medium": 2, "High": 2}
        for package in packages:
            package_id = package["id"]
            route = package["route"]
            assert package["tour"] in TOURS
            fee = GUIDE_DAILY_USD * package["days"] if package["tour"] == "Guided" else 0
            assert guide_cost(package) == fee * Decimal("0.70")
            assert land_cost(package) == (package["usd"] + fee) * Decimal("0.70")
            assert route[0] == route[-1], package_id
            check_itinerary(package)
        print(f"{country}: checked {len(packages)} packages")
    print("Catalog, guide costs, map references, itineraries, and discussion checks passed.")


if __name__ == "__main__":
    main()
