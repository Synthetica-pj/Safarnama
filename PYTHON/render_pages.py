"""Add visitor content and form state to the complete HTML pages."""

import re
from html import escape, unescape
from string import Template

from PYTHON.site_paths import BLOG_ARTICLES, HTML_COMPONENTS, HTML_PAGES, PACKAGE_PAGES


# Pages and reusable components are looked up by filename without .html.
TEMPLATES = {
    path.stem: Template(path.read_text(encoding="utf-8"))
    for folder in (HTML_PAGES, HTML_COMPONENTS)
    for path in folder.rglob("*.html")
}
BUILT_IN_BLOG_IDS = {
    path.stem.removeprefix("blog-")
    for path in BLOG_ARTICLES.glob("blog-*.html")
}
PACKAGE_IDS = {path.stem.upper() for path in PACKAGE_PAGES.glob("*.html")}
# The available blog destinations are the options already listed on the form.
BLOG_COUNTRIES = {
    unescape(country)
    for country in re.findall(r'<option value="([^"]+)"\$\{choose_country_\w+\}', TEMPLATES["write-blog"].template)
}
DAY_REFERENCE = re.compile(r"\bdays?(?:[ \t]+|-)\d+(?:\s*(?:[–-]|to)\s*\d+)?\b", re.IGNORECASE)


def escape_html(value):
    return escape(str(value), quote=True)


def render_template(template_name, **values):
    # Escape user and catalog text before passing it in. Rendered HTML can be inserted as-is.
    return TEMPLATES[template_name].substitute(values)


def story_paragraph(line):
    text = DAY_REFERENCE.sub(
        lambda match: render_template("story-day", text=match[0]).strip(),
        escape_html(line),
    )
    return render_template("story-paragraph", text=text)


def blog_photo(url, lazy=True):
    loading = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return render_template("photo", url=escape_html(url), alt="Photo supplied by the writer", loading=loading).strip()


def render_form_page(page, select_name, selected_value, **fields):
    # The template has one choose_ slot beside each dropdown option.
    label = re.sub(r"[^a-z0-9]+", "_", selected_value.lower()).strip("_") or "empty"
    selected_slot = f"choose_{select_name}_{label}"
    for slot in TEMPLATES[page].get_identifiers():
        if slot.startswith("choose_"):
            fields[slot] = " selected" if slot == selected_slot else ""
    return render_template(page, **fields)


def rating_values(star_ratings):
    review_count = len(star_ratings)
    review_word = "review" if review_count == 1 else "reviews"
    return {"score": f"{sum(star_ratings) / review_count:.1f}", "count": f"{review_count} {review_word}"}


def card_ratings(reviews):
    stars_by_package = {}
    for review in reviews:
        stars_by_package.setdefault(review["id"], []).append(review["stars"])
    return {
        package_id: render_template(
            "card-rating", url=f"/packages/{escape_html(package_id)}#reviews", **rating_values(stars)
        )
        for package_id, stars in stars_by_package.items()
    }


def package_listing(page, reviews):
    ratings = card_ratings(reviews)
    fields = {}
    for name in TEMPLATES[page].get_identifiers():
        if not name.startswith("rating_"):
            continue
        package_id = name.removeprefix("rating_")
        fields[f"hide_profile_{package_id}"] = " hidden" if package_id in ratings else ""
        fields[name] = ratings.get(package_id, "")
    return render_template(page, **fields)


def guest_blog_card(blog):
    country = blog["country"]
    href = f'/blogs/{escape_html(blog["id"])}'
    return render_template("blog-card",
        url=href, cover=blog_photo(blog["cover_photo"]),
        country=escape_html(country), title=escape_html(blog["title"]), author=escape_html(blog["name"]), summary=escape_html(blog["summary"]),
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
            initial=escape_html(entry["name"][:1].upper()), name=escape_html(entry["name"]), stars=stars, text=escape_html(entry["text"]),
        ))
    return render_template("discussion-list", entries="".join(rows))


def flash(message, error=False):
    if not message:
        return ""
    status = "alert" if error else "status"
    kind = "error" if error else "success"
    return render_template("notice", kind=kind, role=status, message=escape_html(message))


def package_activity(package_id, reviews):
    package_reviews = [review for review in reviews if review["id"] == package_id]
    stars = [review["stars"] for review in package_reviews]
    return dict(
        rating=render_template("trip-rating", **rating_values(stars)) if stars else "",
        reviews=discussion(package_reviews, True),
    )


def package_page(package_id, reviews, values, message="", error=False):
    return render_form_page(package_id.lower(), "stars", values.get("stars", ""),
        **package_activity(package_id, reviews), message=flash(message, error),
        name=escape_html(values.get("name", "")), text=escape_html(values.get("text", "")),
    )


def guest_cards(blogs):
    return "".join(guest_blog_card(blog) for blog in blogs)


def blogs_page(blogs):
    return render_template("blog-list", guest_cards=guest_cards(blogs))


def blog_comments(blog_id, comments):
    return discussion([entry for entry in comments if entry["id"] == blog_id])


def story_page(blog, comments, values, message="", error=False):
    blog_id = blog["id"]
    discussion_fields = dict(
        comments=blog_comments(blog_id, comments), message=flash(message, error),
        name=escape_html(values.get("name", "")), text=escape_html(values.get("text", "")),
    )
    if blog_id in BUILT_IN_BLOG_IDS:
        return render_template(f"blog-{blog_id}", **discussion_fields)
    return render_template("guest-article",
        page_title=escape_html(blog["title"] + " · Safarnama"),
        title=escape_html(blog["title"]), author=escape_html(blog["name"]), country=escape_html(blog["country"]),
        cover=blog_photo(blog["cover_photo"], lazy=False),
        article="".join(story_paragraph(line) for line in blog["paragraphs"]),
        comment_action=escape_html(f"/blogs/{blog_id}#comments"),
        **discussion_fields,
    )


def write_page(values, message="", error=False):
    return render_form_page("write-blog", "country", values.get("country", ""),
        message=flash(message, error), name=escape_html(values.get("name", "")), title=escape_html(values.get("title", "")),
        text=escape_html(values.get("text", "")),
    )
