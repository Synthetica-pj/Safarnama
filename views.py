from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode

from catalog import (
    COUNTRIES, DAYS, GROUPS, PACES, PACKAGES_BY_ID, THEMES, TIERS, TOURS,
    guide_cost, land_cost, matching_packages, money, tier_label,
)
from data.daily_plans import DAILY_PLANS
from data.maldives_itineraries import GREEN_TAX_SOURCE
from data.package_planning import PACKAGE_PLANNING
from data.routes import (
    ITINERARIES, ITINERARY_CHECK_DATE, LOCAL_RATES_PER_USD, LOCAL_RATE_SOURCES, checkpoint,
)
from data.stories import PHOTOS, STORY_RESOURCES, STORY_TEXT
from settings import FORMSPREE_ID


TEMPLATES = {
    path.stem: Template(path.read_text(encoding="utf-8"))
    for path in (Path(__file__).parent / "templates").glob("*.html")
}


def e(value):
    return escape(str(value), quote=True)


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


def rating(package_id, reviews):
    stars = [review["stars"] for review in reviews if review["id"] == package_id and not review.get("sample")]
    if not stars:
        return "No reviews yet"
    noun = "review" if len(stars) == 1 else "reviews"
    return f'<span class="star" aria-hidden="true">★</span> {sum(stars) / len(stars):.1f} ({len(stars)} {noun})'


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
        rating=rating(package_id, reviews), guide_note=guide_note, actions=actions(package_id),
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
    return TEMPLATES["home"].substitute(
        search=search, featured_packages=collection(featured, currency, reviews),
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
        return '<p class="empty inline">Be the first to share your experience.</p>'
    rows = []
    for entry in entries:
        stars = ""
        if with_stars:
            stars = f'<span class="star" aria-label="{entry["stars"]} out of 5 stars">{"★" * entry["stars"]}</span>'
        rows.append(TEMPLATES["discussion-entry"].substitute(
            initial=e(entry["name"][0].upper()), name=e(entry["name"]), stars=stars, text=e(entry["text"]),
        ))
    return '<ul class="discussion">' + "".join(rows) + '</ul>'


def fictional_discussion(title, entries, with_stars=False):
    if not entries:
        return ""
    return TEMPLATES["fictional-discussion"].substitute(title=e(title), entries=discussion(entries, with_stars))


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


def stop_cost(point, currency):
    if point["usd"] is None:
        return "TBD"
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
    return (coverage + f'<p class="caption">{e(record["gap"])}</p>'
            + f'<p class="caption">Sources checked {ITINERARY_CHECK_DATE} · {" · ".join(links)}</p>')


def itinerary_budget(package, plan, stops, currency):
    priced = [point for point in stops if point["usd"] is not None]
    rate = ""
    if priced:
        total = sum(point["usd"] for point in priced)
        low_total = any(point["evidence"]["fee"]["starting_at"] for point in priced)
        qualifier = "at least " if low_total else ""
        known = money(total, currency, cents=True)
        remainder = money(land_cost(package) - total, currency, cents=True)
        note = f"Published prices shown here total {qualifier}{known}. At those prices, {remainder} of the catalog estimate still needs quotes."
        local_currencies = {point["evidence"]["fee"]["currency"] for point in priced}
        rate_links = [
            f'<a href="{e(LOCAL_RATE_SOURCES[code])}">{code} {LOCAL_RATES_PER_USD[code]} per USD</a>'
            for code in sorted(local_currencies.intersection(LOCAL_RATE_SOURCES))
        ]
        if rate_links:
            rate = f'<p class="caption">Conversion uses {", ".join(rate_links)} and the site’s USD/PKR reference rate.</p>'
    else:
        note = "The catalog total is a planning estimate. Current stop charges still need quotes."
    lodging = ""
    if package["country"] == "Maldives":
        lodging = (f'<p class="caption">Check whether your accommodation quote includes '
                   f'<a href="{e(GREEN_TAX_SOURCE)}">Maldives Green Tax</a>. The published rates are '
                   f'{money(6, currency)} per taxable stay day at hotels and guesthouses with up to 50 registered rooms '
                   f'on inhabited islands, and {money(12, currency)} at resorts and most other tourist accommodation.</p>')
    return (f'<section class="notice"><h3>Land cost notes</h3><p>{e(note)}</p>'
            f'<p>{e(plan["budget"])}</p>{rate}{lodging}</section>')


def package_page(package, currency, reviews, values=None, message="", error=False):
    package_id = package["id"]
    country = package["country"]
    photo_key = package_photo_key(package)
    itinerary = ITINERARIES.get(package_id)
    reviews_here = [review for review in reviews if review["id"] == package_id]
    tour = TOURS[package["tour"]]
    guide = guide_cost(package)
    guide_breakdown = ""
    if guide:
        guide_breakdown = (f'<dl class="guide-breakdown"><div><dt>Base land estimate</dt><dd>{money(package["usd"], currency)}</dd></div>'
                           f'<div><dt>Guide allowance</dt><dd>{money(guide, currency)}</dd></div></dl>')
    ordered = [checkpoint(package, number) for number in range(1, len(package["route"]) + 1)]
    map_image = f"/assets/routes/{package_id.lower()}.png?v=geo-1"
    map_alt = " → ".join(point["name"] for point in ordered)
    planning = PACKAGE_PLANNING.get(package_id)
    daily_notes = "".join(
        f'<li><h3>Day {day}</h3><p>{e(description)}</p></li>'
        for day, description in enumerate(DAILY_PLANS[package_id], start=1)
    )
    notes = []
    for index, point in enumerate(ordered):
        if itinerary:
            first_day, last_day = point["first_day"], point["last_day"]
            dates = f"Day {first_day}" if first_day == last_day else f"Days {first_day}–{last_day}"
        elif index == 0:
            dates = "Arrival"
        elif index == len(ordered) - 1:
            dates = "Return"
        else:
            dates = ""
        day_label = f'<p class="stop-day">{dates}</p>' if dates else ""
        price = stop_cost(point, currency)
        stop_id = f'stop-{point["package_id"]}-{point["stop_number"]}'
        description = point["description"]
        if planning and 0 < index < len(ordered) - 1:
            description = planning["visits"][index - 1]
        onward = ""
        if point.get("onward"):
            onward = f'<p class="onward-travel"><strong>Onward travel.</strong> {e(point["onward"])}</p>'
        notes.append(TEMPLATES["checkpoint"].substitute(
            id=e(stop_id), number=point["stop_number"], day_label=day_label,
            name=e(point["name"]), description=e(description), time=e(point["time"]),
            price=e(price), onward=onward, evidence=stop_evidence(point),
        ))
    if itinerary:
        itinerary_intro = (f'<p>{e(itinerary["summary"])}</p>'
                           '<p class="caption">Transfer times and fares are TBD unless a step lists a published figure.</p>'
                           + itinerary_budget(package, itinerary, ordered, currency))
    elif planning:
        itinerary_intro = (f'<p>{e(planning["summary"])}</p><div class="notice"><h3>What to price</h3>'
                           f'<p>{e(planning["budget"])}</p></div><p class="caption">Planning outline · Exact transport, '
                           'admissions and accommodation are TBD until checked for your dates.</p>')
    else:
        itinerary_intro = (f'<p>This suggested split covers {package["days"]} days, including transfers and overnight stays. '
                           'TBD marks figures awaiting verification.</p>')
    return TEMPLATES["package"].substitute(
        country=e(country), country_url=e("/packages?" + urlencode({"country": country})),
        cover=photo(photo_key, lazy=False), heading=heading(package["title"], kicker=country),
        days=package["days"], tour=e(tour), credit=photo_credit(photo_key),
        map_image=e(map_image), map_alt=e(map_alt),
        price=money(land_cost(package), currency), guide_breakdown=guide_breakdown, tier=e(package["tier"]),
        pace=e(" / ".join(PACES[key] for key in package["pace"])),
        groups=e(" · ".join(GROUPS[key] for key in package["groups"])),
        rating=rating(package_id, reviews), actions=actions(package_id),
        consult_url=e("/consultancy?" + urlencode({"package": package_id})),
        itinerary_intro=itinerary_intro, daily_notes=daily_notes, checkpoints="".join(notes),
        reviews=discussion([entry for entry in reviews_here if not entry.get("sample")], True),
        perspectives=fictional_discussion("Fictional trip feedback",
                                          [entry for entry in reviews_here if entry.get("sample")], True),
        message=flash(message, error),
        review_form=discussion_form(f"/packages/{package_id}#reviews", values or {}, True),
    )


def blogs_page(blogs):
    return TEMPLATES["blogs"].substitute(blogs="".join(blog_card(blog) for blog in blogs))


def story_page(blog, comments, values=None, message="", error=False):
    country = blog["country"]
    cover = blog.get("photos", [None])[0]
    paragraphs = blog.get("paragraphs") or STORY_TEXT[blog["id"]]
    article = "".join(f"<p>{e(paragraph)}</p>" for paragraph in paragraphs)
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
        message=flash(message, error), comments=discussion([entry for entry in comments_here if not entry.get("sample")]),
        perspectives=fictional_discussion("Fictional discussion", [entry for entry in comments_here if entry.get("sample")]),
        form=discussion_form(post_url + "#comments", values or {}),
    )


def write_page(values, message="", error=False):
    return TEMPLATES["write"].substitute(
        message=flash(message, error), name=e(values.get("name", "")), title=e(values.get("title", "")),
        country=select("country", "Destination", {c: c for c in COUNTRIES}, values.get("country", ""), "Optional"),
        text=e(values.get("text", "")),
    )


def consultancy(currency="USD", package=None):
    configured = bool(FORMSPREE_ID)
    status = "" if configured else '<p class="notice">The inquiry inbox is awaiting setup. You can see the fields below.</p>'
    disabled = "" if configured else " disabled"
    destination = f'https://formspree.io/f/{e(FORMSPREE_ID)}' if configured else "/consultancy"
    country = package["country"] if package else ""
    photo_key = "Consultancy hikers"
    title = package["title"] if package else ""
    brief = (f'<p class="selected-trip">Planning <strong>{e(title)}</strong></p><input type="hidden" name="package" value="{e(title)}">'
             if title else "")
    budget_currency = select("budget_currency", "Budget currency", {"USD": "USD", "PKR": "PKR"}, currency, "Choose a currency")
    styles = {"Guided": "Guided", "Self-guided": "Self-guided", "Either": "Either"}
    help_options = {"Routes": "Route and transport", "Stays": "Stays and activities", "Full trip": "The full trip"}
    return TEMPLATES["consultancy"].substitute(
        cover=photo(photo_key, lazy=False), credit=photo_credit(photo_key), form_action=destination,
        status=status, brief=brief, country=e(country), budget_currency=budget_currency,
        travel_style=select("travel_style", "Travel style", styles, first="Any style"),
        help=select("help", "Help needed", help_options, first="Choose an option"), disabled=disabled,
    )
