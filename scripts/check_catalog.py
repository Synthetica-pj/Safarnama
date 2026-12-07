"""Check the catalog and report gaps in single-option filter combinations."""

import sys
from collections import Counter
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from catalog import COUNTRIES, DAYS, GROUPS, PACES, PACKAGES_BY_ID, THEMES, TIERS, TOURS
from catalog import country_packages, matching_packages
from data.routes import COORDINATES, proposed_flights
from data.seed import BLOGS, COMMENTS, REVIEWS


def main():
    assert len(COUNTRIES) == 10, "Expected ten countries"
    assert len(PACKAGES_BY_ID) == 60, "Expected 60 distinct package IDs"
    assert (len(BLOGS), len(REVIEWS), len(COMMENTS)) == (6, 10, 8)
    groups = {"tour": TOURS, "group": GROUPS, "days": DAYS, "budget": TIERS, "theme": THEMES, "pace": PACES}
    labels = list(groups)
    for country in COUNTRIES:
        packages = country_packages(country)
        assert Counter(package["tier"] for package in packages) == {"Low": 2, "Medium": 2, "High": 2}
        assert len(proposed_flights(country)) == 10
        for package in packages:
            route = package["route"]
            assert route[0] == route[-1], package["id"]
            assert all(stop in COORDINATES[country] for stop in route), package["id"]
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
    print("Catalog counts, budget tiers, route endpoints, map points and seed counts passed.")


if __name__ == "__main__":
    main()
