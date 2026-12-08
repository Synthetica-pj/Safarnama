from decimal import Decimal, ROUND_HALF_UP

from data.catalog import PACKAGES
from settings import GUIDE_DAILY_USD, USD_TO_PKR


COUNTRIES = list(dict.fromkeys(package["country"] for package in PACKAGES))
THEMES = {"CH": "Culture & history", "NH": "Nature & hiking", "FC": "Food & culinary"}
PACES = {"R": "Relaxed", "M": "Moderate", "A": "Adventurous"}
GROUPS = {"Solo": "Solo", "Fr": "Friends (2–5)", "Grp": "Group travel (6+)"}
TOURS = {"Guided": "Guided", "Self": "Self-guided"}
DAYS = {"short": "1–7 days", "medium": "8–14 days", "long": "15+ days"}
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


def rounded_amount(amount, currency, *, cents=False):
    amount = Decimal(amount)
    if currency == "PKR":
        amount *= USD_TO_PKR
    precision = Decimal("0.01") if cents and currency == "USD" else Decimal("1")
    return amount.quantize(precision, rounding=ROUND_HALF_UP)


def format_amount(amount, currency):
    return f"PKR {amount:,}" if currency == "PKR" else f"${amount:,}"


def money(amount, currency, *, cents=False):
    return format_amount(rounded_amount(amount, currency, cents=cents), currency)


def guide_price_breakdown(package, currency):
    base = rounded_amount(base_land_cost(package), currency)
    total = rounded_amount(land_cost(package), currency)
    return format_amount(base, currency), format_amount(total - base, currency)


def tier_label(tier, country, currency):
    prices = [daily_price(item) for item in country_packages(country) if item["tier"] == tier]
    if not prices:
        return tier
    return f"{tier} · {money(min(prices), currency)} to {money(max(prices), currency)} per day"


def matching_packages(query):
    matches = []
    country = query.get("country", [""])[0]
    groups = [
        ("tour", lambda p: [p["tour"]]),
        ("group", lambda p: p["groups"]),
        ("days", lambda p: ["short" if p["days"] <= 7 else "medium" if p["days"] <= 14 else "long"]),
        ("budget", lambda p: [p["tier"]]),
        ("theme", lambda p: p["themes"]),
        ("pace", lambda p: p["pace"]),
    ]
    for package in PACKAGES:
        if country and package["country"] != country:
            continue
        if all(not query.get(key) or set(query[key]).intersection(values(package)) for key, values in groups):
            matches.append(package)
    return matches
