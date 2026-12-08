import re
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode

from catalog import (
    COUNTRIES, DAYS, GROUPS, PACES, PACKAGES_BY_ID, THEMES, TIERS, TOURS,
    guide_cost, guide_price_breakdown, land_cost, matching_packages, money, tier_label,
)
from data.maldives_itineraries import GREEN_TAX_SOURCE
from data.package_planning import PACKAGE_PLANNING
from data.routes import (
    ITINERARIES, LOCAL_RATES_PER_USD, LOCAL_RATE_SOURCES, route_checkpoints,
)
from data.stories import PHOTOS, STORY_RESOURCES, STORY_TEXT
from settings import CONSULTANCY_EMAIL, FORMSPREE_ID


TEMPLATES = {
    path.stem: Template(path.read_text(encoding="utf-8"))
    for path in (Path(__file__).parent / "templates").glob("*.html")
}
DAY_REFERENCE = re.compile(r"\bdays?(?:[ \t]+|-)\d+(?:\s*(?:[–-]|to)\s*\d+)?\b", re.IGNORECASE)


def e(value):
    return escape(str(value), quote=True)


def day_text(text):
    return DAY_REFERENCE.sub(lambda match: f"<strong>{match[0]}</strong>", e(text))


def paragraphs(text):
    return "".join(f"<p>{day_text(line)}</p>" for line in text.splitlines() if line.strip())


def link(path, label, style="button"):
    return f'<a class="{style}" href="{e(path)}">{e(label)}</a>'


def layout(title, body, path="/", currency="USD", return_url="/"):
    section = path.removeprefix("/").split("/", 1)[0]
    current = ' aria-current="page"'
    return TEMPLATES["layout"].substitute(
        title=e(f"{title} · Safarnama"), body=body, return_url=e(return_url),
        home_current=current if not section else "", packages_current=current if section == "packages" else "",
        blogs_current=current if section == "blogs" else "", consultancy_current=current if section == "consultancy" else "",
        usd_active=str(currency == "USD").lower(), pkr_active=str(currency == "PKR").lower(),
    )


def heading(title, description="", kicker=""):
    extra = f'<p class="place">{e(kicker)}</p>' if kicker else ""
    intro = f'<p>{e(description)}</p>' if description else ""
    return f'<div class="page-heading">{extra}<h1>{e(title)}</h1>{intro}</div>'


def photo(country, lazy=True, url=None, alt=None):
    item = PHOTOS.get(country)
    if url is None and not item:
        return '<span class="image-fallback" aria-hidden="true"></span>'
    url = url or item["url"]
    alt = alt or (item["alt"] if item else "")
    mode = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="{e(url)}" alt="{e(alt)}"{mode} decoding="async">'


def photo_credit(country):
    item = PHOTOS.get(country)
    if not item:
        return ""
    attribution = f'{item["license"]}. {item["changes"]}'
    return (f'Destination photo by <a href="{e(item["source"])}" title="{e(attribution)}">'
            f'{e(item["author"])}</a> · {e(item["location"])}')


def package_photo_key(package):
    package_id = package["id"]
    if package_id in PHOTOS:
        return package_id
    return package["country"]


def select(name, label, options, value="", first="Any", *, required=False):
    option_html = [f'<option value=""{" selected" if not value else ""}>{e(first)}</option>']
    for key, text in options.items():
        state = " selected" if key == value else ""
        option_html.append(f'<option value="{e(key)}"{state}>{e(text)}</option>')
    choices = "".join(option_html)
    requirement = " required" if required else ""
    return f'<label class="select-field"><span>{e(label)}</span><select name="{name}"{requirement}>{choices}</select></label>'


def review_stars(package_id, reviews, *, from_safarnama=False):
    return [
        review["stars"] for review in reviews
        if review["id"] == package_id and bool(review.get("sample")) == from_safarnama
    ]


def rating(package_id, reviews):
    stars = review_stars(package_id, reviews)
    if not stars:
        return ""
    noun = "review" if len(stars) == 1 else "reviews"
    return f'<span class="star" aria-hidden="true">★</span> {sum(stars) / len(stars):.1f} ({len(stars)} {noun})'


def card_rating(package_id, reviews):
    stars = review_stars(package_id, reviews)
    source = "Visitor reviews"
    if not stars:
        stars = review_stars(package_id, reviews, from_safarnama=True)
        source = "Safarnama profiles"
    if not stars:
        return ""
    return TEMPLATES["card-rating"].substitute(
        url=f"/packages/{e(package_id)}#reviews", score=f"{sum(stars) / len(stars):.1f}", source=source,
    )


def actions(package_id):
    return TEMPLATES["actions"].substitute(id=e(package_id))


def package_card(package, currency, reviews):
    package_id = package["id"]
    country = package["country"]
    href = f"/packages/{package_id}"
    tour = TOURS[package["tour"]]
    themes = "".join(f'<span class="tag {key.lower()}">{e(THEMES[key])}</span>' for key in package["themes"])
    groups = " · ".join(GROUPS[key] for key in package["groups"])
    pace = " / ".join(PACES[key] for key in package["pace"])
    guide_note = " · Guide allowance included" if guide_cost(package) else ""
    return TEMPLATES["package-card"].substitute(
        id=e(package_id), url=e(href), cover=photo(package_photo_key(package)), country=e(country),
        days=package["days"], title=e(package["title"]), themes=themes, tour=e(tour), pace=e(pace),
        groups=e(groups), tier=e(package["tier"]), price=money(land_cost(package), currency),
        rating=card_rating(package_id, reviews), guide_note=guide_note, actions=actions(package_id),
    )


def collection(packages, currency, reviews):
    return '<div class="package-grid">' + "".join(package_card(p, currency, reviews) for p in packages) + '</div>'


def blog_card(blog):
    country = blog["country"]
    href = f'/blogs/{e(blog["id"])}'
    cover = blog.get("photos", [None])[0]
    return TEMPLATES["blog-card"].substitute(
        url=href, cover=photo(country, url=cover, alt="Photo supplied by the writer" if cover else None),
        country=e(country), title=e(blog["title"]), author=e(blog["name"]), summary=e(blog["summary"]),
    )


def home(currency, reviews, blogs):
    search = (
        select("country", "Destination", {c: c for c in COUNTRIES}, first="Choose a country")
        + select("days", "Trip length", DAYS, first="Any length")
        + select("group", "Travel group", GROUPS, first="Any group size")
    )
    featured = [PACKAGES_BY_ID[key] for key in ("PK1", "MV2", "JP2")]
    hunza = featured[0]
    hero_trip = TEMPLATES["hero-trip"].substitute(
        cover=photo(package_photo_key(hunza)), country=e(hunza["country"]), days=hunza["days"],
        tour=e(TOURS[hunza["tour"]]), title=e(hunza["title"]),
        price=money(land_cost(hunza), currency), url=f'/packages/{e(hunza["id"])}#route',
    )
    return TEMPLATES["home"].substitute(
        search=search, hero_trip=hero_trip, featured_packages=collection(featured, currency, reviews),
        featured_blogs="".join(blog_card(blog) for blog in blogs[:3]),
        about_photo=photo("PK3"), about_credit=photo_credit("PK3"),
    )


def filter_box(name, label, options, query):
    items = []
    active = query.get(name, [])
    for key, text in options.items():
        checked = " checked" if key in active else ""
        items.append(f'<label><input type="checkbox" name="{name}" value="{e(key)}"{checked}><span>{e(text)}</span></label>')
    return f'<fieldset><legend>{e(label)}</legend>{"".join(items)}</fieldset>'


def filter_chips(query, country, currency):
    labels = {"tour": TOURS, "group": GROUPS, "days": DAYS, "theme": THEMES, "pace": PACES,
              "budget": {t: tier_label(t, country, currency) for t in TIERS}}
    chips = []
    for name, options in labels.items():
        for value in query.get(name, []):
            if value not in options:
                continue
            rest = [(key, item) for key, values in query.items() for item in values if (key, item) != (name, value)]
            chips.append(f'<a class="tag remove" href="/packages?{e(urlencode(rest))}" aria-label="Remove {e(options[value])}">{e(options[value])} <span aria-hidden="true">×</span></a>')
    return '<div class="tags active-filters">' + "".join(chips) + '</div>' if chips else ""


def catalog_page(query, currency, reviews):
    country = query.get("country", [""])[0]
    if country not in COUNTRIES:
        country = ""
    matches = matching_packages(query)
    filters = (
        filter_box("tour", "Tour type", TOURS, query) + filter_box("group", "Group size", GROUPS, query)
        + filter_box("days", "Trip length", DAYS, query)
        + filter_box("budget", "Budget", {t: tier_label(t, country, currency) for t in TIERS}, query)
        + filter_box("theme", "Theme", THEMES, query) + filter_box("pace", "Pace", PACES, query)
    )
    reset_link = "/packages?" + urlencode({"country": country}) if country else "/packages"
    results = collection(matches, currency, reviews) if matches else (
        '<div class="empty"><h3>No packages match all of your selected filters.</h3>'
        '<p>Try removing one filter.</p>' + link(reset_link, "Clear filters", "button outline") + "</div>"
    )
    return TEMPLATES["catalog"].substitute(
        heading=heading("Explore packages", "Compare routes, travel styles and the estimated land cost per person.", country),
        cover=photo(country, lazy=False) if country else "",
        destination=select("country", "Destination", {c: c for c in COUNTRIES}, country, "All countries"),
        filters=filters, reset_link=e(reset_link), chips=filter_chips(query, country, currency),
        result_count=f"{len(matches)} {'package' if len(matches) == 1 else 'packages'}", results=results,
    )


def discussion(entries, with_stars=False):
    if not entries:
        return ""
    rows = []
    for entry in entries:
        stars = ""
        if with_stars:
            stars = f'<span class="star" aria-label="{entry["stars"]} out of 5 stars">{"★" * entry["stars"]}</span>'
        rows.append(TEMPLATES["discussion-entry"].substitute(
            initial=e(entry["name"][0].upper()), name=e(entry["name"]), stars=stars, text=e(entry["text"]),
        ))
    return '<ul class="discussion">' + "".join(rows) + '</ul>'


def discussion_feed(entries, with_stars=False):
    visitors = [entry for entry in entries if not entry.get("sample")]
    written = [entry for entry in entries if entry.get("sample")]
    content = discussion(visitors, with_stars)
    if written:
        content += TEMPLATES["discussion-archive"].substitute(entries=discussion(written, with_stars))
    return content


def flash(message, error=False):
    if not message:
        return ""
    status = "alert" if error else "status"
    cls = "error" if error else "success"
    return f'<p class="notice {cls}" role="{status}">{e(message)}</p>'


def discussion_form(path, values, with_stars=False):
    stars = ""
    if with_stars:
        choices = {str(x): f"{x} {'star' if x == 1 else 'stars'}" for x in range(1, 6)}
        stars = select("stars", "Rating", choices, values.get("stars", ""), "Choose a rating", required=True)
    return TEMPLATES["discussion-form"].substitute(
        url=e(path), name=e(values.get("name", "")), text=e(values.get("text", "")),
        stars=stars, kind="review" if with_stars else "comment",
    )


def stop_facts(point, currency):
    facts = []
    if "TBD" not in point["time"]:
        facts.append(f'<span>Visit time <strong>{e(point["time"])}</strong></span>')
    if point["usd"] is not None:
        facts.append(f'<span>Published price <strong>{e(stop_cost(point, currency))}</strong></span>')
    return f'<p class="stop-facts">{"".join(facts)}</p>' if facts else ""


def stop_cost(point, currency):
    converted = money(point["usd"], currency, cents=True)
    fee = point["evidence"]["fee"]
    original = f'{fee["currency"]} {fee["amount"]:,}'
    if currency != fee["currency"]:
        converted += f" ({original} published)"
    return "From " + converted if fee["starting_at"] else converted


def stop_evidence(point):
    if "evidence" not in point:
        label = "Map location" if "openstreetmap.org" in point["source"] else "Source"
        return f'<p class="caption"><a href="{e(point["source"])}">{label}</a></p>' if point["source"] else ""
    record = point["evidence"]
    links = [f'<a href="{e(record["source"])}">{e(record["label"])}</a>']
    if record["second_source"]:
        links.append(f'<a href="{e(record["second_source"])}">Additional source</a>')
    if point["map_source"]:
        links.append(f'<a href="{e(point["map_source"])}">Approximate map point</a>')
    fee = record["fee"]
    coverage = f'<p class="caption">{e(fee["coverage"])}</p>' if fee is not None else ""
    return coverage + f'<p class="caption">Sources · {" · ".join(links)}</p>'


def itinerary_budget(package, plan, stops, currency):
    local_currencies = {point["evidence"]["fee"]["currency"] for point in stops if point["usd"] is not None}
    rate_links = [
        f'<a href="{e(LOCAL_RATE_SOURCES[code])}">{code} {LOCAL_RATES_PER_USD[code]} per USD</a>'
        for code in sorted(local_currencies.intersection(LOCAL_RATE_SOURCES))
    ]
    exchange_note = ""
    if rate_links:
        exchange_note = f'<p class="caption">Checkpoint conversions use {", ".join(rate_links)} and the site’s USD/PKR exchange rate.</p>'
    lodging = ""
    if package["country"] == "Maldives":
        lodging = (f'<p class="caption">Check whether your accommodation quote includes '
                   f'<a href="{e(GREEN_TAX_SOURCE)}">Maldives Green Tax</a>. The published rates are '
                   f'{money(6, currency)} per taxable stay day at hotels and guesthouses with up to 50 registered rooms '
                   f'on inhabited islands, and {money(12, currency)} at resorts and most other tourist accommodation.</p>')
    return TEMPLATES["travel-budget"].substitute(
        price=money(land_cost(package), currency), budget=day_text(plan["budget"]), exchange_note=exchange_note, lodging=lodging,
    )


def package_page(package, currency, reviews, values=None, message="", error=False):
    package_id = package["id"]
    country = package["country"]
    photo_key = package_photo_key(package)
    itinerary = ITINERARIES.get(package_id)
    reviews_here = [review for review in reviews if review["id"] == package_id]
    tour = TOURS[package["tour"]]
    guide_breakdown = ""
    if package["tour"] == "Guided":
        base, guide = guide_price_breakdown(package, currency)
        guide_breakdown = TEMPLATES["guide-breakdown"].substitute(base=base, guide=guide)
    ordered = route_checkpoints(package)
    map_image = f"/assets/routes/{package_id.lower()}.png?v=geo-1"
    map_alt = " → ".join(point["name"] for point in ordered)
    planning = PACKAGE_PLANNING.get(package_id)
    notes = []
    for index, point in enumerate(ordered):
        first_day, last_day = point["first_day"], point["last_day"]
        dates = f"Day {first_day}" if first_day == last_day else f"Days {first_day}–{last_day}"
        day_label = f'<p class="stop-day"><strong>{dates}</strong></p>'
        stop_id = f'stop-{point["package_id"]}-{point["stop_number"]}'
        onward = ""
        confirmation = point["confirmation"]
        confirm = f'<p class="stop-confirmation"><strong>What to confirm</strong> {day_text(confirmation)}</p>'
        if point.get("onward") and index + 1 < len(ordered):
            next_id = f'stop-{package_id}-{point["stop_number"] + 1}'
            onward = TEMPLATES["onward-travel"].substitute(
                next_id=e(next_id), destination=e(ordered[index + 1]["name"]), description=paragraphs(point["onward"]),
                confirm=confirm,
            )
            confirm = ""
        notes.append(TEMPLATES["checkpoint"].substitute(
            id=e(stop_id), number=point["stop_number"], day_label=day_label,
            name=e(point["name"]), description=paragraphs(point["description"]),
            facts=stop_facts(point, currency), onward=onward, confirm=confirm, evidence=stop_evidence(point),
        ))
    plan = itinerary or planning
    itinerary_intro = paragraphs(plan["summary"]) if plan else ""
    budget = itinerary_budget(package, plan, ordered, currency) if plan else ""
    review_score = rating(package_id, reviews_here)
    review_list = discussion_feed(reviews_here, True)
    return TEMPLATES["package"].substitute(
        country=e(country), country_url=e("/packages?" + urlencode({"country": country})),
        cover=photo(photo_key, lazy=False), heading=heading(package["title"], kicker=country),
        days=package["days"], tour=e(tour), credit=photo_credit(photo_key),
        map_image=e(map_image), map_alt=e(map_alt),
        price=money(land_cost(package), currency), guide_breakdown=guide_breakdown, tier=e(package["tier"]),
        pace=e(" / ".join(PACES[key] for key in package["pace"])),
        groups=e(" · ".join(GROUPS[key] for key in package["groups"])),
        rating=f"<p>{review_score}</p>" if review_score else "", actions=actions(package_id),
        consult_url=e("/consultancy?" + urlencode({"package": package_id})),
        itinerary_intro=itinerary_intro, budget=budget, checkpoints="".join(notes),
        reviews=review_list,
        message=flash(message, error),
        review_form=discussion_form(f"/packages/{package_id}#reviews", values or {}, True),
    )


def blogs_page(blogs):
    return TEMPLATES["blogs"].substitute(blogs="".join(blog_card(blog) for blog in blogs))


def story_page(blog, comments, values=None, message="", error=False):
    country = blog["country"]
    cover = blog.get("photos", [None])[0]
    paragraphs = blog.get("paragraphs") or STORY_TEXT[blog["id"]]
    article = "".join(f"<p>{day_text(paragraph)}</p>" for paragraph in paragraphs)
    resource = STORY_RESOURCES.get(blog["id"])
    source = f'<p class="caption story-source">{link(resource[1], resource[0], "text-link")}</p>' if resource else ""
    description = "Photo supplied by the writer" if cover else photo_credit(country)
    extra = "".join(photo(country, url=url, alt="Photo supplied by the writer") for url in blog.get("photos", [])[1:])
    post_url = f'/blogs/{e(blog["id"])}'
    comments_here = [entry for entry in comments if entry["id"] == blog["id"]]
    return TEMPLATES["story"].substitute(
        heading=heading(blog["title"], "By " + blog["name"], country),
        cover=photo(country, lazy=False, url=cover, alt="Photo supplied by the writer" if cover else None),
        credit=description, article=article, photos=extra, source=source,
        message=flash(message, error), comments=discussion_feed(comments_here),
        form=discussion_form(post_url + "#comments", values or {}),
    )


def write_page(values, message="", error=False):
    return TEMPLATES["write"].substitute(
        message=flash(message, error), name=e(values.get("name", "")), title=e(values.get("title", "")),
        country=select("country", "Destination", {c: c for c in COUNTRIES}, values.get("country", ""), "Optional"),
        text=e(values.get("text", "")),
    )


def consultancy(currency="USD", package=None, values=None, error="", draft=""):
    values = values or {}
    configured = bool(FORMSPREE_ID)
    local_url = "/consultancy?" + urlencode({"package": package["id"]}) if package else "/consultancy"
    destination = f"https://formspree.io/f/{FORMSPREE_ID}" if configured else local_url
    status = flash(error, True)
    submit_label = "Send to consultant"
    disabled = "" if configured or CONSULTANCY_EMAIL else " disabled"
    if not configured and CONSULTANCY_EMAIL:
        submit_label = "Prepare email"
        status += '<p class="caption">Prepare your inquiry here, then send it from your email app.</p>'
    elif not configured:
        status += '<p class="notice">The inquiry inbox is awaiting setup.</p>'
    if draft:
        status = TEMPLATES["consultancy-draft"].substitute(draft_url=e(draft))
    country = values.get("destination", package["country"] if package else "")
    photo_key = "Consultancy hikers"
    title = package["title"] if package else ""
    brief = (f'<p class="selected-trip">Planning <strong>{e(title)}</strong></p><input type="hidden" name="package" value="{e(title)}">'
             if title else "")
    budget_currency = select("budget_currency", "Budget currency", {"USD": "USD", "PKR": "PKR"},
                             values.get("budget_currency", currency), "Choose a currency")
    styles = {"Guided": "Guided", "Self-guided": "Self-guided", "Either": "Either"}
    help_options = {"Routes": "Route and transport", "Stays": "Stays and activities", "Full trip": "The full trip"}
    return TEMPLATES["consultancy"].substitute(
        cover=photo(photo_key, lazy=False), credit=photo_credit(photo_key), form_action=e(destination),
        status=status, brief=brief, country=e(country), budget_currency=budget_currency,
        travel_style=select("travel_style", "Travel style", styles, values.get("travel_style", ""), "Any style"),
        help=select("help", "Help needed", help_options, values.get("help", ""), "Choose an option"),
        disabled=disabled, submit_label=submit_label,
        **{field: e(values.get(field, "")) for field in (
            "name", "email", "departure_city", "travelers", "travel_dates", "budget", "message",
        )},
    )
