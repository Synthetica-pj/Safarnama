"""Check the catalog and report gaps in single-option filter combinations."""

import re
import sys
from collections import Counter
from decimal import Decimal
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalog import COUNTRIES, DAYS, GROUPS, PACES, PACKAGES, PACKAGES_BY_ID, THEMES, TIERS, TOURS
from catalog import country_packages, guide_cost, land_cost, matching_packages
from data.daily_plans import DAILY_PLANS
from data.package_planning import PACKAGE_PLANNING
from data.pakistan_itineraries import PAKISTAN_ITINERARIES
from data.route_legs import RESEARCHED_LEG_NOTES, ROUTE_LEGS
from data.routes import route_checkpoints
from data.seed import BLOGS, COMMENTS, REVIEWS
from data.stories import PHOTO_LOCATIONS, PHOTOS, STORY_TEXT
from settings import GUIDE_DAILY_USD


def main():
    assert len(COUNTRIES) == 10, "Expected ten countries"
    assert len(PACKAGES) == len(PACKAGES_BY_ID) == 60, "Expected 60 distinct package IDs"
    assert len(BLOGS) == 6
    review_counts = Counter(review["id"] for review in REVIEWS)
    assert all(5 <= review_counts[package_id] <= 10 for package_id in PACKAGES_BY_ID)
    assert all(review.get("sample") for review in REVIEWS)
    assert DAILY_PLANS.keys() | PAKISTAN_ITINERARIES.keys() == PACKAGES_BY_ID.keys()
    assert not DAILY_PLANS.keys() & PAKISTAN_ITINERARIES.keys()
    assert ROUTE_LEGS.keys() == PACKAGE_PLANNING.keys()
    assert DAILY_PLANS.keys() == ROUTE_LEGS.keys() | RESEARCHED_LEG_NOTES.keys()
    blog_ids = {blog["id"] for blog in BLOGS}
    assert len(blog_ids) == len(BLOGS), "Expected distinct blog IDs"
    assert all(review["id"] in PACKAGES_BY_ID for review in REVIEWS), "Review points to a missing package"
    assert all(comment["id"] in blog_ids for comment in COMMENTS), "Comment points to a missing blog"
    comment_counts = Counter(comment["id"] for comment in COMMENTS)
    assert all(comment_counts[story_id] == 6 for story_id in blog_ids)
    assert all(comment.get("sample") for comment in COMMENTS)
    assert STORY_TEXT.keys() == blog_ids
    assert all(len(" ".join(article).split()) > 300 for article in STORY_TEXT.values())
    assert all(PHOTOS[key]["location"] == PHOTO_LOCATIONS[key] for key in PACKAGES_BY_ID)
    groups = {"tour": TOURS, "group": GROUPS, "days": DAYS, "budget": TIERS, "theme": THEMES, "pace": PACES}
    labels = list(groups)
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
            if package_id in DAILY_PLANS:
                daily_notes = DAILY_PLANS[package_id]
                assert len(daily_notes) == package["days"] and all(daily_notes), package_id
                legs = ROUTE_LEGS.get(package_id) or RESEARCHED_LEG_NOTES[package_id]
                assert len(legs) == len(route) - 1, package_id
            assert route[0] == route[-1], package_id
            covered_days = set()
            inline_days = []
            for number, point in enumerate(route_checkpoints(package), start=1):
                assert (point["package_id"], point["stop_number"]) == (package_id, number)
                assert point["position"] is not None, (package_id, number)
                first, last = point["first_day"], point["last_day"]
                assert 1 <= first <= last <= package["days"], (package_id, number)
                assert point["description"] and point["confirmation"], (package_id, number)
                assert bool(point["onward"]) == (number < len(route)), (package_id, number)
                described_days = [int(day) for day in re.findall(r"^Day (\d+)\.", point["description"], re.M)]
                travel_days = [int(day) for day in re.findall(r"^Day (\d+)\.", point["onward"], re.M)]
                if package_id in PAKISTAN_ITINERARIES:
                    checkpoint_days = list(range(first, last + 1))
                    if first != last:
                        assert described_days == checkpoint_days, (package_id, number)
                    covered_days.update(checkpoint_days)
                    covered_days.update(travel_days)
                else:
                    inline_days.extend(described_days + travel_days)
            expected = range(1, package["days"] + 1)
            if package_id in PAKISTAN_ITINERARIES:
                assert covered_days == set(expected), package_id
            else:
                assert inline_days == list(expected), package_id
        gaps = 0
        examples = []
        for combination in product(*[["", *values] for values in groups.values()]):
            query = {key: [value] for key, value in zip(labels, combination) if value}
            query["country"] = [country]
            if not matching_packages(query):
                gaps += 1
                if len(examples) < 3:
                    examples.append(", ".join(f"{key}={value[0]}" for key, value in query.items() if key != "country"))
        print(f'{country}: {len(packages)} packages, {gaps} empty combinations')
        for example in examples:
            print("  " + example)
    print("Catalog, guide costs, route points, daily plans, story length and sample discussion checks passed.")


if __name__ == "__main__":
    main()
