"""Calculate the base land estimates and budget tiers."""

from decimal import Decimal, ROUND_HALF_UP

from data.catalog import PACKAGES
from settings import GUIDE_DAILY_USD


COUNTRIES = list(dict.fromkeys(package["country"] for package in PACKAGES))
THEMES = {"CH": "Culture & history", "NH": "Nature & hiking", "FC": "Food & culinary"}
PACES = {"R": "Relaxed", "M": "Moderate", "A": "Adventurous"}
GROUPS = {"Solo": "Solo", "Fr": "Friends (2–5)", "Grp": "Group travel (6+)"}
TOURS = {"Guided": "Guided", "Self": "Self-guided"}
TIERS = ("Low", "Medium", "High")
PACKAGES_BY_ID = {package["id"]: package for package in PACKAGES}
PACKAGE_PRICE_FACTOR = Decimal("0.70")


def base_land_cost(package):
    return Decimal(package["usd"]) * PACKAGE_PRICE_FACTOR


def guide_cost(package):
    return GUIDE_DAILY_USD * package["days"] * PACKAGE_PRICE_FACTOR if package["tour"] == "Guided" else Decimal(0)


def land_cost(package):
    return base_land_cost(package) + guide_cost(package)


def daily_price(package):
    return land_cost(package) / package["days"]


def country_packages(country):
    return [package for package in PACKAGES if package["country"] == country]


for country in COUNTRIES:
    by_daily_price = sorted(country_packages(country), key=lambda package: (daily_price(package), package["id"]))
    for position, package in enumerate(by_daily_price):
        package["tier"] = TIERS[position // 2]


def rounded_usd(amount):
    return Decimal(amount).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
