import json
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import urlencode

from catalog import (
    COUNTRIES, DAYS, GROUPS, PACES, PACKAGES_BY_ID, THEMES, TIERS, TOURS,
    country_packages, matching_packages, money, other_packages, tier_label,
)
from data.routes import AIRPORTS, checkpoint, proposed_flights
from data.stories import PHOTOS, STORY_TEXT
from settings import FORMSPREE_ID, RATE_SOURCE, USD_TO_PKR


LAYOUT = Template((Path(__file__).parent / "templates" / "layout.html").read_text(encoding="utf-8"))
NAV = [("/", "Home", "Home"), ("/packages", "Packages", "Packages"), ("/blogs", "Blogs", "Blogs"),
       ("/consultancy", "Consultancy", "Consult")]
FAQ = [
    ("What’s included in a package estimate?", "The catalog shows an estimated land cost per person for the whole trip. Airfare is separate. Check the itinerary for the stops and any verified expenses."),
    ("Can I travel without a guide?", "Yes. Choose Self-guided to find independent trips. A package marked Guided or self-guided supports both styles."),
    ("Does selecting a flight reserve a seat?", "The flight row helps you set an itinerary date. Confirm current schedules and availability with the operating airline before making plans."),
    ("Can I change the currency?", "Switch between USD and PKR at the top of any page. The switch keeps your filters and uses a single reference rate throughout the site."),
    ("Do I need an account to browse or share?", "The catalog and blogs are open to everyone. Likes stay in your browser, and you can share any package using its direct link."),
]


def e(value):
    return escape(str(value), quote=True)


def link(path, label, style="button"):
    return f'<a class="{style}" href="{e(path)}">{e(label)}</a>'


def layout(title, body, path="/", currency="USD", return_url="/", map_page=False):
    desktop = []
    mobile = []
    for href, name, short in NAV:
        selected = path == href if href == "/" else path.startswith(href)
        current = ' aria-current="page"' if selected else ""
        desktop.append(f'<a href="{href}"{current}>{name}</a>')
        mobile.append(f'<a href="{href}"{current}>{short}</a>')
    desktop.extend(['<a href="/about">About us</a>', '<a href="/#faq">FAQ</a>'])
    buttons = "".join(
        f'<button type="submit" name="currency" value="{code}" aria-pressed="{str(currency == code).lower()}">{code}</button>'
        for code in ("USD", "PKR")
    )
    map_assets = ""
    if map_page:
        map_assets = (
            '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" '
            'integrity="sha256-p4NxAoJBhIINfQ3ynHUuTqJWvYRbVNhMZ5Urd+CBcxg=" crossorigin="">'
            '<script defer src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" '
            'integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>'
            '<script defer src="/assets/route-map.js"></script>'
        )
    return LAYOUT.substitute(title=e(f"{title} · Safarnama"), body=body, desktop_nav="".join(desktop),
                             mobile_nav="".join(mobile), currency_buttons=buttons, return_url=e(return_url), head=map_assets)


def heading(title, description="", kicker=""):
    extra = f'<p class="place">{e(kicker)}</p>' if kicker else ""
    intro = f'<p>{e(description)}</p>' if description else ""
    return f'<div class="page-heading">{extra}<h1>{e(title)}</h1>{intro}</div>'


def photo(country, extra_class="", lazy=True, url=None, alt=None):
    item = PHOTOS.get(country)
    if url is None and not item:
        return '<span class="image-fallback" aria-hidden="true"></span>'
    url = url or item["url"]
    alt = alt or (item["alt"] if item else "")
    mode = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img class="{extra_class}" src="{e(url)}" alt="{e(alt)}"{mode} decoding="async">'


def photo_credit(country):
    item = PHOTOS.get(country)
    if not item:
        return ""
    return (f'<a href="{e(item["source"])}">{e(item["author"])}</a>'
            f' · <a href="{e(item["license_url"])}">{e(item["license"])}</a>')


def select(name, label, options, value="", first="Any"):
    option_html = [f'<option value=""{" selected" if not value else ""}>{e(first)}</option>']
    for key, text in options.items():
        state = " selected" if key == value else ""
        option_html.append(f'<option value="{e(key)}"{state}>{e(text)}</option>')
    choices = "".join(option_html)
    return f'<label class="select-field"><span>{e(label)}</span><select name="{name}">{choices}</select></label>'


def rating(package_id, reviews):
    stars = [review["stars"] for review in reviews if review["id"] == package_id]
    if not stars:
        return "No reviews yet"
    label = "review" if len(stars) == 1 else "reviews"
    return f'<span class="star" aria-hidden="true">★</span> {sum(stars) / len(stars):.1f} ({len(stars)} {label})'


def actions(package_id):
    return (f'<div class="actions"><button class="like" data-like="{e(package_id)}" aria-pressed="false">'
            '<span aria-hidden="true">♡</span> <span>Like</span></button>'
            f'<button data-share="/packages/{e(package_id)}">Share</button></div>')


def package_card(package, currency, reviews, selected_flight=""):
    package_id = package["id"]
    country = package["country"]
    href = f"/packages/{package_id}"
    if selected_flight:
        href += "?" + urlencode({"flight": selected_flight})
    tour = "Guided or self-guided" if package["tour"] == "Both" else TOURS[package["tour"]]
    themes = "".join(f'<span class="tag {key.lower()}">{e(THEMES[key])}</span>' for key in package["themes"])
    groups = " · ".join(GROUPS[key] for key in package["groups"])
    pace = " / ".join(PACES[key] for key in package["pace"])
    return f"""
      <article class="package-card">
        <a class="card-cover" href="{e(href)}" tabindex="-1" aria-hidden="true">{photo("Cappadocia" if package_id == "TR2" else country)}
          <span class="card-glass">{e(country)} <span>{package["days"]} days</span></span>
        </a>
        <div class="card-body">
          <h3><a href="{e(href)}">{e(package["title"])}</a></h3>
          <div class="tags">{themes}</div>
          <p class="card-meta">{e(tour)} · {e(pace)}<br>{e(groups)} · {package["tier"]} budget</p>
          <div class="card-price"><strong>{money(package["usd"], currency)}</strong><span>{rating(package_id, reviews)}</span></div>
          <p class="caption">Estimated land cost per person · Flights excluded</p>
          <div class="card-bottom">{link(href, "View package", "button primary")}{actions(package_id)}</div>
        </div>
      </article>"""


def collection(packages, currency, reviews, flight=""):
    return '<div class="package-grid">' + "".join(package_card(p, currency, reviews, flight) for p in packages) + '</div>'


def blog_card(blog):
    country = blog["country"]
    href = f'/blogs/{e(blog["id"])}'
    cover = blog.get("photos", [None])[0]
    return f"""
      <article class="blog-card"><a href="{href}" tabindex="-1" aria-hidden="true" class="blog-cover">
        {photo(country, url=cover, alt="Photo supplied by the writer" if cover else None)}</a>
        <div class="card-body"><p class="place">{e(country)}</p>
          <h3><a href="{href}">{e(blog["title"])}</a></h3>
          <p class="caption">By {e(blog["name"])}</p><p>{e(blog["summary"])}</p>
          <a class="text-link" href="{href}">Read the story</a>
        </div>
      </article>"""


def section_header(title, description="", href=None, label=None):
    description = f"<p>{e(description)}</p>" if description else ""
    action = link(href, label, "button outline") if href else ""
    return f'<div class="section-heading"><div><h2>{e(title)}</h2>{description}</div>{action}</div>'


def home(currency, reviews, blogs):
    search = (
        select("country", "Destination", {c: c for c in COUNTRIES}, first="Choose a country")
        + select("days", "Trip length", DAYS, first="Any length")
        + select("budget", "Budget", {t: t for t in TIERS}, first="Any budget")
    )
    faqs = "".join(f'<details><summary>{e(question)}</summary><p>{e(answer)}</p></details>' for question, answer in FAQ)
    featured = [PACKAGES_BY_ID[key] for key in ("PK1", "UZ2", "JP2")]
    return f"""
      <section class="hero">
        {photo("Pakistan", "hero-photo", lazy=False)}
        <div class="hero-content">
          <h1>Find your next safar</h1>
          <p>Compare 60 travel packages across 10 countries and find a trip that fits your pace.</p>
        </div>
        <form class="hero-search" action="/packages" method="get" aria-label="Find a travel package">
          {search}<button class="button primary" type="submit">Browse packages</button>
        </form>
        <span class="hero-credit">Attabad Lake, Hunza · {photo_credit("Pakistan")}</span>
      </section>
      <section class="section">
        {section_header("Featured packages", "Start with these routes or explore the full catalog.", "/packages", "All packages")}
        {collection(featured, currency, reviews)}
      </section>
      <section class="section stories">
        {section_header("Featured blogs", "Travel notes from our community.", "/blogs", "All blogs")}
        <div class="blog-grid">{"".join(blog_card(blog) for blog in blogs[:3])}</div>
      </section>
      <section class="section faq" id="faq">
        <div><h2>Frequently asked questions</h2><p>What to know before you choose a trip.</p></div>
        <div>{faqs}</div>
      </section>"""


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


def flights_section(flights, selected, country, query):
    if not country:
        return '<p class="empty inline">Choose a country to see flights.</p>'
    cards = []
    rest = [(key, item) for key, values in query.items() if key != "flight" for item in values]
    for flight in flights:
        active = selected is not None and flight["id"] == selected["id"]
        params = rest if active else rest + [("flight", flight["id"])]
        route = " → ".join(AIRPORTS[stop][0] for stop in flight["stops"])
        note = "Direct" if len(flight["stops"]) == 2 else "1 connection"
        cards.append(f"""
          <a class="flight{' selected' if active else ''}" href="/packages?{e(urlencode(params))}#flights"
            aria-label="{'Clear' if active else 'Select'} {e(flight['airline'])} flight on {e(flight['label'])}">
            <span class="airline"><span class="airline-logo" aria-hidden="true">{e(flight["code"])}</span>
              <strong>{e(flight["airline"])}</strong>{'<span class="tag">Selected</span>' if active else ''}</span>
            <span class="flight-route">{e(route)}</span>
            <span class="caption">{e(flight["label"])} · {e(flight["time"])} · {flight["duration"]} · {note}</span>
          </a>""")
    note = "Dates are for itinerary planning. Check the airline for current schedules and availability."
    return f"""
      <section class="flights" id="flights" aria-label="Starting date">
        <div class="section-heading"><div><h2>Choose a starting date</h2><p>{note}</p></div>
          <div class="scroll-buttons"><button type="button" data-scroll="-1" aria-label="Previous flights">‹</button>
            <button type="button" data-scroll="1" aria-label="Next flights">›</button></div></div>
        <div class="flight-row" tabindex="0" aria-label="Flights to {e(country)}">{"".join(cards)}</div>
      </section>"""


def catalog_page(query, currency, reviews):
    country = query.get("country", [""])[0]
    if country not in COUNTRIES:
        country = ""
    matches = matching_packages(query)
    alternatives = other_packages(matches, country)
    flights = proposed_flights(country)
    selected = next((f for f in flights if f["id"] == query.get("flight", [""])[0]), None)
    filters = (
        filter_box("tour", "Tour type", TOURS, query) + filter_box("group", "Group size", GROUPS, query)
        + filter_box("days", "Trip length", DAYS, query)
        + filter_box("budget", "Budget", {t: tier_label(t, country, currency) for t in TIERS}, query)
        + filter_box("theme", "Theme", THEMES, query) + filter_box("pace", "Pace", PACES, query)
    )
    state = f'<input type="hidden" name="flight" value="{e(selected["id"])}">' if selected else ""
    reset_link = "/packages?" + urlencode({"country": country}) if country else "/packages"
    results = collection(matches, currency, reviews, selected["id"] if selected else "") if matches else (
        '<div class="empty"><h3>No packages match all of your selected filters.</h3>'
        '<p>Try removing one filter.</p>' + link(reset_link, "Clear filters", "button outline") + "</div>"
    )
    more = ""
    if alternatives:
        more = section_header("Other packages") + collection(alternatives, currency, reviews, selected["id"] if selected else "")
    return f"""
      <div class="section catalog">
        {heading("Explore packages", "Compare estimated land costs, trip lengths and travel styles.")}
        <form action="/packages" class="filters" method="get" id="filters">
          <div class="filter-top">{select("country", "Destination", {c: c for c in COUNTRIES}, country, "All countries")}
            <button type="submit" class="button primary">Apply filters</button>{link(reset_link, "Clear filters", "button outline")}
          </div>
          <details open><summary>Trip filters</summary><div class="filter-grid">{filters}</div>
            <p class="caption">Budget tiers vary by country. Flights excluded.</p></details>
          {state}
        </form>
        {filter_chips(query, country, currency)}
        {flights_section(flights, selected, country, query)}
        <div class="results">{section_header(f"{len(matches)} {'package' if len(matches) == 1 else 'packages'}", country)}
          {results}</div>{more}
      </div>"""


def discussion(entries, with_stars=False):
    if not entries:
        return '<p class="empty inline">Be the first to share your experience.</p>'
    rows = []
    for entry in entries:
        stars = ""
        if with_stars:
            stars = f'<span class="star" aria-label="{entry["stars"]} out of 5 stars">{"★" * entry["stars"]}</span>'
        rows.append(f"""
          <li><span class="avatar" aria-hidden="true">{e(entry["name"][0].upper())}</span>
            <div><strong>{e(entry["name"])}</strong> {stars}<p>{e(entry["text"])}</p></div></li>""")
    return '<ul class="discussion">' + "".join(rows) + '</ul>'


def flash(message, error=False):
    if not message:
        return ""
    status = "alert" if error else "status"
    cls = "error" if error else "success"
    return f'<p class="notice {cls}" role="{status}">{e(message)}</p>'


def discussion_form(path, values, with_stars=False):
    stars = ""
    if with_stars:
        stars = select("stars", "Rating", {str(x): f"{x} {'star' if x == 1 else 'stars'}" for x in range(1, 6)},
                       values.get("stars", ""), "Choose a rating").replace('<select name="stars">', '<select name="stars" required>')
    button = "Post review" if with_stars else "Post comment"
    return f"""
      <form method="post" action="{e(path)}" class="stack form-box">
        <label>Name<input name="name" required maxlength="80" autocomplete="name" value="{e(values.get('name', ''))}"></label>
        {stars}<label>Your {'review' if with_stars else 'comment'}<textarea name="text" required maxlength="1600" rows="4">{e(values.get('text', ''))}</textarea></label>
        <button class="button primary">{button}</button>
      </form>"""


def package_page(package, currency, reviews, query, values=None, message="", error=False):
    package_id = package["id"]
    country = package["country"]
    reviews_here = [review for review in reviews if review["id"] == package_id]
    flight = next((f for f in proposed_flights(country) if f["id"] == query.get("flight", [""])[0]), None)
    start = f'<p>Starting date <strong>{e(flight["label"])}</strong> · {e(flight["airline"])}</p>' if flight else ""
    ordered = [checkpoint(stop, country, index) for index, stop in enumerate(package["route"])]
    map_data = [{"name": point["name"], "position": point["position"], "time": point["time"],
                 "cost": money(point["usd"], currency) if point["usd"] is not None else "TBD"}
                for point in ordered]
    encoded_points = e(json.dumps(map_data, ensure_ascii=False))
    notes = []
    visit_stops = len(ordered) - 2
    for point in ordered:
        index = len(notes)
        if index == 0:
            dates = "Arrival"
        elif index == len(ordered) - 1:
            dates = "Return"
        else:
            first_day = 1 + (index - 1) * package["days"] // visit_stops
            last_day = index * package["days"] // visit_stops
            dates = f"Day {first_day}" if first_day == last_day else f"Days {first_day}–{last_day}"
        price = money(point["usd"], currency) if point["usd"] is not None else "TBD"
        source_label = "Map location" if "openstreetmap.org" in point["source"] else "Source"
        evidence = f'<a href="{e(point["source"])}">{source_label}</a>' if point["source"] else ""
        notes.append(f'<li><p class="place">{dates}</p><h3>{e(point["name"])}</h3><p>{e(point["description"])}</p>'
                     f'<p class="caption">Visit time {e(point["time"])} · Stop cost {price} {evidence}</p></li>')
    related = [p for p in country_packages(country) if p["id"] != package_id]
    page_url = f"/packages/{package_id}"
    if flight:
        page_url += "?" + urlencode({"flight": flight["id"]})
    return f"""
      <div class="section detail">
        <a class="back" href="/packages?{e(urlencode({'country': country}))}">‹ Packages in {e(country)}</a>
        <div class="detail-hero">{photo("Cappadocia" if package_id == "TR2" else country, lazy=False)}<div>{heading(package["title"], kicker=country)}</div></div>
        <div class="detail-grid">
          <section class="map-shell"><h2>Route map</h2>
            <div id="route-map" data-points="{encoded_points}" aria-label="Map of the package route">
              <p class="map-fallback">The complete route is listed in order in the itinerary.</p>
            </div>
            <div class="map-buttons" hidden><button data-map="play">Play</button><button data-map="pause">Pause</button><button data-map="replay">Replay</button></div>
            <p class="caption" id="map-status">Map points are approximate planning locations.</p>
          </section>
          <aside class="summary"><h2>Trip summary</h2>
            <p><strong>{package["days"]} days</strong> · {package["tier"]} budget</p>
            <p>{e("Guided or self-guided" if package["tour"] == "Both" else TOURS[package["tour"]])} · {e(" / ".join(PACES[key] for key in package["pace"]))}</p>
            <p>{e(" · ".join(GROUPS[key] for key in package["groups"]))}</p>
            <p class="price">{money(package["usd"], currency)}</p>
            <p class="caption">Estimated land cost per person · Flights excluded</p>
            <p>{rating(package_id, reviews)}</p>{start}{actions(package_id)}
          </aside>
        </div>
        <div class="reading"><section class="itinerary"><h2>Itinerary</h2>
          <p>This suggested split covers {package["days"]} days, including transfers and overnight stays. Admission, transport and accommodation costs can vary. TBD marks figures awaiting verification.</p>
          <ol class="stops">{"".join(notes)}</ol></section>
          {f'<figure class="destination-photo">{photo(country)}<figcaption>Destination photo · {photo_credit(country)}</figcaption></figure>' if country in PHOTOS else ''}
          <section id="reviews"><h2>Package reviews</h2>{flash(message, error)}
            {discussion(reviews_here, True)}{discussion_form(page_url + "#reviews", values or {}, True)}
          </section>
        </div>
        <div class="related">{section_header("More in " + country)}{collection(related, currency, reviews)}</div>
      </div>"""


def blogs_page(blogs):
    return f"""
      <div class="section">{heading("Travel blogs", "Routes, practical lessons and stories from the road.")}
        <div class="section-heading">{link("/blogs/write", "Write a blog", "button primary")}</div>
        <div class="blog-grid">{"".join(blog_card(blog) for blog in blogs)}</div>
      </div>"""


def story_page(blog, comments, values=None, message="", error=False):
    country = blog["country"]
    cover = blog.get("photos", [None])[0]
    paragraphs = blog.get("paragraphs") or STORY_TEXT[blog["id"]]
    article = "".join(f"<p>{e(paragraph)}</p>" for paragraph in paragraphs)
    description = "Destination photo · " + photo_credit(country) if not cover else "Photo supplied by the writer"
    extra = "".join(photo(country, url=url, alt="Photo supplied by the writer") for url in blog.get("photos", [])[1:])
    post_url = f'/blogs/{e(blog["id"])}'
    return f"""
      <article class="section blog-article">
        <a href="/blogs" class="back">‹ All blogs</a>
        {heading(blog["title"], "By " + blog["name"], country)}
        <figure>{photo(country, lazy=False, url=cover, alt="Photo supplied by the writer" if cover else None)}
          <figcaption>{description}</figcaption></figure>
        <div class="reading article-copy">{article}{extra}</div>
        <section class="reading" id="comments"><h2>Comments</h2>{flash(message, error)}
          {discussion([entry for entry in comments if entry["id"] == blog["id"]])}
          {discussion_form(post_url + "#comments", values or {})}
        </section>
      </article>"""


def write_page(values, message="", error=False):
    return f"""
      <section class="section narrow">{heading("Write a blog", "Share a trip and what you learned along the way.")}
        {flash(message, error)}
        <form class="stack form-box" action="/blogs/write" method="post" enctype="multipart/form-data" id="blog-form">
          <label>Name<input name="name" maxlength="80" autocomplete="name" value="{e(values.get('name', ''))}" required></label>
          <label>Email<input type="email" name="email" autocomplete="email" maxlength="254" required><small>Your email stays private.</small></label>
          <label>Title<input name="title" maxlength="130" value="{e(values.get('title', ''))}" required></label>
          {select("country", "Destination", {c: c for c in COUNTRIES}, values.get("country", ""), "Optional")}
          <label>Story<textarea name="text" maxlength="8000" rows="9" required>{e(values.get('text', ''))}</textarea></label>
          <label>Photos<input name="photos" type="file" accept="image/jpeg,image/png" multiple required>
            <small>Choose 1–3 JPG or PNG pictures. The first picture becomes the cover.</small></label>
          <p class="notice error" data-form-error hidden role="alert"></p>
          <button class="button primary">Publish story</button>
        </form>
      </section>"""


def consultancy():
    configured = bool(FORMSPREE_ID)
    status = "" if configured else '<p class="notice">The class demo inquiry inbox is awaiting setup.</p>'
    disabled = "" if configured else " disabled"
    destination = f'https://formspree.io/f/{e(FORMSPREE_ID)}' if configured else "/consultancy"
    return f"""
      <section class="section narrow">{heading("Travel consultancy", "Tell us where you’d like to go and what you’d like help planning.")}
        {status}<form class="stack form-box" action="{destination}" method="post" id="consult-form">
          <label>Email<input type="email" name="email" autocomplete="email" required maxlength="254"{disabled}></label>
          <label>Where do you want to travel? Tell us everything.<textarea name="message" rows="7" required maxlength="3000"{disabled}></textarea></label>
          <p class="notice" data-consult-status role="status" hidden></p>
          <button class="button primary"{disabled}>Send to consultant</button>
        </form>
      </section>"""


def about():
    return f"""
      <section class="section narrow">{heading("About us", "Safarnama is a university demonstration built by a first-semester team.")}
        <figure class="destination-photo">{photo("Pakistan", lazy=False)}
          <figcaption>Attabad Lake, Hunza · {photo_credit("Pakistan")}</figcaption>
        </figure>
        <p>Safarnama means travelogue. We made a place to compare guided and independent journeys, explore a route and read what other travelers learned.</p>
        <p>Our catalog brings together 60 trips in ten countries. It is free to explore and share.</p>
        {link("/packages", "Explore packages", "button primary")}
      </section>"""


def credits():
    items = "".join(f'<li>{e(country)} · {e(item["alt"])} · {photo_credit(country)}</li>' for country, item in PHOTOS.items())
    return f"""
      <section class="section narrow">{heading("Photo credits", "Photographs are credited to their original creators.")}
        <ul class="credits">{items}</ul><h2>Currency reference</h2>
        <p>The presentation uses PKR {USD_TO_PKR:.2f} per USD.
          <a href="{e(RATE_SOURCE)}">State Bank of Pakistan reference</a></p>
      </section>"""
