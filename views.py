"""Fill the HTML templates with prices, itineraries and form values."""

import re
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode

from catalog import (
    COUNTRIES, GROUPS, PACES, PACKAGES, PACKAGES_BY_ID, THEMES, TOURS,
    base_land_cost, guide_cost, land_cost, rounded_usd,
)
from data.package_photos import PHOTOS
from settings import CONSULTANCY_EMAIL, USD_TO_PKR


TEMPLATE_FOLDER = Path(__file__).parent / "templates"
TEMPLATES = {
    path.stem: Template(path.read_text(encoding="utf-8"))
    for path in TEMPLATE_FOLDER.rglob("*.html")
}
DAY_REFERENCE = re.compile(r"\bdays?(?:[ \t]+|-)\d+(?:\s*(?:[–-]|to)\s*\d+)?\b", re.IGNORECASE)


def escape_html(value):
    return escape(str(value), quote=True)


def render_template(template_name, **values):
    # Escape user and catalog text before passing it in. Rendered HTML can be inserted as-is.
    return TEMPLATES[template_name].substitute(values)


def day_text(text):
    return DAY_REFERENCE.sub(lambda match: f"<strong>{match[0]}</strong>", escape_html(text))


def paragraphs(text):
    return "".join(f"<p>{day_text(line)}</p>" for line in text.splitlines() if line.strip())


def price_value(amount, subtract=0):
    # Render a USD fallback. The browser can format the same amount in either currency.
    usd = rounded_usd(amount) - rounded_usd(subtract)
    return render_template("price-value", amount=amount, subtract=subtract, usd=f"${usd:,}").strip()


def layout(title, body, path="/", initial_currency="USD"):
    section = path.removeprefix("/").split("/", 1)[0]
    current = ' aria-current="page"'
    return render_template("layout",
        title=escape_html(f"{title} · Safarnama"), body=body,
        home_current=current if not section else "", packages_current=current if section == "packages" else "",
        blogs_current=current if section == "blogs" else "", consultancy_current=current if section == "consultancy" else "",
        initial_currency=initial_currency, pkr_rate=USD_TO_PKR,
    )


def heading(title, description="", kicker=""):
    place = f'<p class="place">{escape_html(kicker)}</p>' if kicker else ""
    intro = f'<p>{escape_html(description)}</p>' if description else ""
    return render_template("page-heading", place=place, title=escape_html(title), description=intro)


def photo(photo_key, lazy=True, url=None, alt=None):
    default_url, default_alt = PHOTOS.get(photo_key, ("", ""))
    url = url or default_url
    alt = alt or default_alt
    loading = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return render_template("photo", url=escape_html(url), alt=escape_html(alt), loading=loading).strip()


def select(name, label, options, value="", first="Any", *, required=False):
    choices = []
    for option_value, option_label in [("", first), *options.items()]:
        selected = " selected" if option_value == value else ""
        choices.append(render_template(
            "select-option", value=escape_html(option_value), selected=selected, label=escape_html(option_label),
        ))
    return render_template(
        "select-field", name=escape_html(name), label=escape_html(label), options="".join(choices),
        required=" required" if required else "",
    )


def review_stars(package_id, reviews, *, from_profile=False):
    return [
        review["stars"] for review in reviews
        if review["id"] == package_id and bool(review.get("from_profile")) == from_profile
    ]


def trip_rating(package_id, reviews):
    stars = review_stars(package_id, reviews)
    if not stars:
        return ""
    count = len(stars)
    noun = "review" if count == 1 else "reviews"
    return render_template("trip-rating", score=f"{sum(stars) / count:.1f}", count=f"{count} {noun}")


def card_rating(package_id, reviews):
    stars = review_stars(package_id, reviews)
    source = "visitor reviews"
    if not stars:
        stars = review_stars(package_id, reviews, from_profile=True)
        source = "traveler profiles"
    if not stars:
        return ""
    count = len(stars)
    noun = "review" if count == 1 else "reviews"
    return render_template("card-rating",
        url=f"/packages/{escape_html(package_id)}#reviews", score=f"{sum(stars) / count:.1f}",
        count=f"{count} {noun}", source=source,
    )


def actions(package_id):
    return render_template("actions", id=escape_html(package_id))


def package_card(package, reviews):
    package_id = package["id"]
    country = package["country"]
    href = f"/packages/{package_id}"
    tour = TOURS[package["tour"]]
    theme_tags = "".join(
        render_template("theme-tag", theme=theme.lower(), label=escape_html(THEMES[theme]))
        for theme in package["themes"]
    )
    groups = " · ".join(GROUPS[key] for key in package["groups"])
    pace = " / ".join(PACES[key] for key in package["pace"])
    guide_note = " · Guide allowance included" if guide_cost(package) else ""
    land_usd = land_cost(package)
    return render_template("package-card",
        id=escape_html(package_id), url=escape_html(href), cover=photo(package_id), country=escape_html(country),
        days=package["days"], title=escape_html(package["title"]), themes=theme_tags, tour=escape_html(tour), pace=escape_html(pace),
        groups=escape_html(groups), tier=escape_html(package["tier"]), price=price_value(land_usd),
        tour_key=escape_html(package["tour"]), group_keys=escape_html(" ".join(package["groups"])),
        theme_keys=escape_html(" ".join(package["themes"])), pace_keys=escape_html(" ".join(package["pace"])),
        land_usd=land_usd,
        rating=card_rating(package_id, reviews), guide_note=guide_note, actions=actions(package_id),
    )


def collection(packages, reviews):
    cards = "".join(package_card(package, reviews) for package in packages)
    return render_template("package-grid", cards=cards)


def blog_card(blog):
    country = blog["country"]
    href = f'/blogs/{escape_html(blog["id"])}'
    cover = blog.get("photos", [None])[0]
    return render_template("blog-card",
        url=href, cover=photo(country, url=cover, alt="Photo supplied by the writer" if cover else None),
        country=escape_html(country), title=escape_html(blog["title"]), author=escape_html(blog["name"]), summary=escape_html(blog["summary"]),
    )


def home(reviews, blogs):
    featured_packages = [PACKAGES_BY_ID[package_id] for package_id in ("IR6", "MV2", "JP2")]
    blogs_by_id = {blog["id"]: blog for blog in blogs}
    featured_blog_ids = ("2", "4", "3")
    return render_template("home",
        search=render_template("home-search-fields"), featured_packages=collection(featured_packages, reviews),
        featured_blogs="".join(blog_card(blogs_by_id[blog_id]) for blog_id in featured_blog_ids),
        package_count=len(PACKAGES_BY_ID), country_count=len(COUNTRIES),
    )


def catalog_page(reviews):
    return render_template(
        "catalog", results=collection(PACKAGES, reviews), result_count=f"{len(PACKAGES)} packages",
        filter_fields=render_template("catalog-filter-fields"), country_covers=render_template("country-covers"),
    )


def discussion(entries, with_stars=False):
    if not entries:
        return ""
    rows = []
    for entry in entries:
        stars = ""
        if with_stars:
            rating = entry["stars"]
            stars = render_template("review-stars", rating=rating, stars="★" * rating).strip()
        rows.append(render_template("discussion-entry",
            initial=escape_html(entry["name"][0].upper()), name=escape_html(entry["name"]), stars=stars, text=escape_html(entry["text"]),
        ))
    return render_template("discussion-list", entries="".join(rows))


def discussion_feed(entries, with_stars=False):
    visitors = [entry for entry in entries if not entry.get("from_profile")]
    profile_entries = [entry for entry in entries if entry.get("from_profile")]
    content = discussion(visitors, with_stars)
    if profile_entries:
        content += render_template("discussion-archive", entries=discussion(profile_entries, with_stars))
    return content


def flash(message, error=False):
    if not message:
        return ""
    status = "alert" if error else "status"
    kind = "error" if error else "success"
    return render_template("notice", kind=kind, role=status, message=escape_html(message))


def discussion_form(path, values, with_stars=False):
    stars = ""
    if with_stars:
        choices = {str(x): f"{x} {'star' if x == 1 else 'stars'}" for x in range(1, 6)}
        stars = select("stars", "Rating", choices, values.get("stars", ""), "Choose a rating", required=True)
    return render_template("discussion-form",
        url=escape_html(path), name=escape_html(values.get("name", "")), text=escape_html(values.get("text", "")),
        stars=stars, kind="review" if with_stars else "comment",
    )


def package_page(package, reviews, values=None, message="", error=False):
    package_id = package["id"]
    country = package["country"]
    package_reviews = [review for review in reviews if review["id"] == package_id]
    total_usd = land_cost(package)
    land_price = price_value(total_usd)
    guide_breakdown = ""
    if package["tour"] == "Guided":
        base = base_land_cost(package)
        guide_breakdown = render_template(
            "guide-breakdown", base=price_value(base), guide=price_value(total_usd, subtract=base),
        )
    summary = render_template(
        "trip-summary", price=land_price, guide_breakdown=guide_breakdown,
        days=package["days"], tier=escape_html(package["tier"]), tour=escape_html(TOURS[package["tour"]]),
        pace=escape_html(" / ".join(PACES[key] for key in package["pace"])),
        groups=escape_html(" · ".join(GROUPS[key] for key in package["groups"])),
        rating=trip_rating(package_id, package_reviews), actions=actions(package_id),
        consult_url=escape_html("/consultancy?" + urlencode({"package": package_id})),
    )
    header = render_template(
        f"{package_id.lower()}-header", cover=photo(package_id, lazy=False),
        heading=heading(package["title"], kicker=country), days=package["days"], tour=escape_html(TOURS[package["tour"]]),
        detail_rail=render_template("detail-rail"), map_description=render_template("map-description"),
        map_attribution=render_template("map-attribution"), trip_summary=summary,
    )
    return render_template(
        "package", country=escape_html(country), country_url=escape_html("/packages?" + urlencode({"country": country})),
        package_header=header, itinerary=render_template(package_id.lower(), land_cost=land_price),
        reviews=discussion_feed(package_reviews, True), message=flash(message, error),
        review_form=discussion_form(f"/packages/{package_id}#reviews", values or {}, True),
    )


def blogs_page(blogs):
    return render_template("blogs", blogs="".join(blog_card(blog) for blog in blogs))


def story_page(blog, comments, values=None, message="", error=False):
    blog_id = blog["id"]
    country = blog["country"]
    cover = blog.get("photos", [None])[0]
    if "paragraphs" in blog:
        article = paragraphs("\n".join(blog["paragraphs"]))
    else:
        # The bundled articles are plain HTML. Only visitor submissions need escaping.
        article = TEMPLATES[f"article-{blog_id}"].template
    country_key = country.lower().replace(" ", "-")
    if cover:
        cover_image = photo(country, lazy=False, url=cover, alt="Photo supplied by the writer")
        credit = "Photo supplied by the writer"
    else:
        cover_image = render_template(f"cover-{country_key}").strip()
        credit = render_template(f"credit-{country_key}").strip()
    extra = "".join(photo(country, url=url, alt="Photo supplied by the writer") for url in blog.get("photos", [])[1:])
    post_url = f"/blogs/{blog_id}"
    comments_here = [entry for entry in comments if entry["id"] == blog_id]
    return render_template("story",
        heading=heading(blog["title"], "By " + blog["name"], country),
        cover=cover_image, credit=credit, article=article, photos=extra,
        message=flash(message, error), comments=discussion_feed(comments_here),
        form=discussion_form(post_url + "#comments", values or {}),
    )


def write_page(values, message="", error=False):
    return render_template("write",
        message=flash(message, error), name=escape_html(values.get("name", "")), title=escape_html(values.get("title", "")),
        country=select("country", "Destination", {c: c for c in COUNTRIES}, values.get("country", ""), "Optional"),
        text=escape_html(values.get("text", "")),
    )


def consultancy(package=None, values=None, error="", draft=""):
    values = values or {}
    form_action = "/consultancy?" + urlencode({"package": package["id"]}) if package else "/consultancy"
    if draft:
        status = render_template("consultancy-draft", draft_url=escape_html(draft))
    else:
        help_template = "consultancy-email-help" if CONSULTANCY_EMAIL else "consultancy-unavailable"
        status = flash(error, True) + render_template(help_template)
    country = values.get("destination", package["country"] if package else "")
    title = package["title"] if package else ""
    brief = render_template("consultancy-trip", title=escape_html(title)) if title else ""
    budget_currency = select("budget_currency", "Budget currency", {"USD": "USD", "PKR": "PKR"},
                             values.get("budget_currency", "USD"), "Choose a currency")
    styles = {"Guided": "Guided", "Self-guided": "Self-guided", "Either": "Either"}
    help_options = {"Routes": "Route and transport", "Stays": "Stays and activities", "Full trip": "The full trip"}
    return render_template("consultancy",
        form_action=escape_html(form_action), currency_default="" if "budget_currency" in values else " data-default-currency",
        status=status, brief=brief, country=escape_html(country), budget_currency=budget_currency,
        travel_style=select("travel_style", "Travel style", styles, values.get("travel_style", ""), "Any style"),
        help=select("help", "Help needed", help_options, values.get("help", ""), "Choose an option"),
        disabled="" if CONSULTANCY_EMAIL else " disabled",
        **{field: escape_html(values.get(field, "")) for field in (
            "name", "email", "departure_city", "travelers", "travel_dates", "budget", "message",
        )},
    )
