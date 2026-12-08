import mimetypes
import re
from email import policy
from email.parser import BytesParser
from http import HTTPStatus
from http.cookies import CookieError, SimpleCookie
from pathlib import Path
from threading import Lock
from urllib.parse import parse_qs, quote, urlencode, urlsplit
from uuid import uuid4
from wsgiref.simple_server import make_server

import views
from catalog import COUNTRIES, PACKAGES_BY_ID
from data.seed import BLOGS, COMMENTS, REVIEWS
from settings import (
    BLOCKED_WORDS, CONSULTANCY_EMAIL, FORMSPREE_ID, MAX_FORM_BYTES,
    MAX_GUEST_POSTS, MAX_PHOTO_BYTES, MAX_PHOTOS,
)


PUBLIC = (Path(__file__).parent / "public").resolve()
GUEST_BLOGS = []
GUEST_PHOTOS = {}
GUEST_REVIEWS = []
GUEST_COMMENTS = []
GUEST_LOCK = Lock()
MAX_DISCUSSION_ENTRIES = 300
EMAIL = re.compile(r"[^\s@]+@[^\s@]+\.[a-zA-Z]{2,}")


class FormError(ValueError):
    pass


def response(start, status, body=b"", headers=()):
    metadata = [("X-Content-Type-Options", "nosniff"), ("Referrer-Policy", "strict-origin-when-cross-origin")]
    start(f"{status} {HTTPStatus(status).phrase}", list(headers) + metadata + [("Content-Length", str(len(body)))])
    return [body]


def redirect(start, path, headers=()):
    return response(start, 303, headers=[("Location", path), *headers])


def preferred_currency(environ):
    cookies = SimpleCookie()
    try:
        cookies.load(environ.get("HTTP_COOKIE", ""))
    except CookieError:
        return "USD"
    value = cookies.get("currency")
    return "PKR" if value and value.value == "PKR" else "USD"


def form_data(environ):
    origin = environ.get("HTTP_ORIGIN")
    host = environ.get("HTTP_HOST", "")
    if origin and urlsplit(origin).netloc.lower() != host.lower():
        raise FormError("Open the form directly on Safarnama and try again.")
    try:
        length = int(environ.get("CONTENT_LENGTH") or "0")
    except ValueError:
        raise FormError("The form size is invalid.") from None
    if length < 1:
        raise FormError("Complete the required fields.")
    if length > MAX_FORM_BYTES:
        raise FormError("The form is too large. Choose smaller photos.")
    raw = environ["wsgi.input"].read(length)
    content_type = environ.get("CONTENT_TYPE", "")
    if content_type.startswith("application/x-www-form-urlencoded"):
        try:
            form = parse_qs(raw.decode("utf-8"), keep_blank_values=True, max_num_fields=30)
        except (ValueError, UnicodeError):
            raise FormError("The form could not be read.") from None
        return {name: values[0].strip() for name, values in form.items()}, []
    if content_type.startswith("multipart/form-data") and "\r" not in content_type and "\n" not in content_type:
        envelope = f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode()
        message = BytesParser(policy=policy.default).parsebytes(envelope + raw)
        if not message.is_multipart() or message.defects:
            raise FormError("The photo form could not be read.")
        fields = {}
        photos = []
        for index, part in enumerate(message.iter_parts()):
            if index >= 20 or part.is_multipart():
                raise FormError("The form contains too many fields.")
            name = part.get_param("name", header="content-disposition")
            value = part.get_payload(decode=True) or b""
            if name == "photos":
                if part.get_filename():
                    photos.append((part.get_content_type(), value))
            elif name and name not in fields:
                fields[name] = value.decode("utf-8", errors="replace").strip()
        return fields, photos
    raise FormError("The form format is unsupported.")


def valid_text(values, field, label, limit):
    value = values.get(field, "")
    if not value:
        raise FormError(f"Enter {label.lower()}.")
    if len(value) > limit:
        raise FormError(f"{label} must have {limit} characters or fewer.")
    words = set(re.findall(r"[a-z]+", value.casefold()))
    if words.intersection(BLOCKED_WORDS):
        raise FormError(f"Remove the blocked wording in {label.lower()} and try again.")
    return value


def consultancy_email_draft(fields, package):
    name = valid_text(fields, "name", "Your name", 80)
    email = valid_text(fields, "email", "Your email", 254)
    if not EMAIL.fullmatch(email):
        raise FormError("Enter a valid email address.")
    destination = valid_text(fields, "destination", "A destination or shortlist", 150)
    brief = [f"Name: {name}", f"Email: {email}", f"Destination: {destination}"]
    if package:
        brief.append(f"Package: {package['title']}")
    for field, label, limit in (
        ("departure_city", "Departure city", 100),
        ("travelers", "Travelers", 3),
        ("travel_dates", "Travel dates", 150),
        ("budget", "Budget per person", 9),
        ("travel_style", "Travel style", 40),
        ("help", "Help needed", 40),
        ("message", "Interests or access needs", 3000),
    ):
        value = fields.get(field, "")
        if len(value) > limit:
            raise FormError(f"{label} must have {limit} characters or fewer.")
        if value:
            if field == "budget" and fields.get("budget_currency") in {"USD", "PKR"}:
                value = f"{fields['budget_currency']} {value}"
            brief.append(f"{label}: {value}")
    subject = quote("Safarnama consultancy inquiry", safe="")
    body = quote("\r\n".join(brief), safe="")
    recipient = quote(CONSULTANCY_EMAIL, safe="@")
    return f"mailto:{recipient}?subject={subject}&body={body}"


def validate_photos(photos):
    if not 1 <= len(photos) <= MAX_PHOTOS:
        raise FormError(f"Choose between one and {MAX_PHOTOS} JPG or PNG photos.")
    for kind, contents in photos:
        png = contents.startswith(b"\x89PNG\r\n\x1a\n") and contents.endswith(b"IEND\xaeB`\x82")
        jpeg = contents.startswith(b"\xff\xd8\xff") and contents.endswith(b"\xff\xd9")
        if not ((kind == "image/jpeg" and jpeg) or (kind == "image/png" and png)):
            raise FormError("Each photo must be a valid JPG or PNG file.")
        if len(contents) > MAX_PHOTO_BYTES:
            raise FormError("Each photo must be 1 MB or smaller.")


def publish_story(fields, photos):
    name = valid_text(fields, "name", "Your name", 80)
    email = fields.get("email", "")
    if len(email) > 254 or not EMAIL.fullmatch(email):
        raise FormError("Enter a valid email address.")
    title = valid_text(fields, "title", "A title", 130)
    story = valid_text(fields, "text", "Your story", 8000)
    validate_photos(photos)
    country = fields.get("country", "")
    key = uuid4().hex[:16]
    photo_paths = [f"/guest-photo/{key}/{index}" for index in range(len(photos))]
    entry = {
        "id": key, "name": name, "title": title, "country": country if country in COUNTRIES else "Travel story",
        "summary": story[:155] + ("…" if len(story) > 155 else ""),
        "paragraphs": [line for line in story.splitlines() if line.strip()],
        "photos": photo_paths,
    }
    with GUEST_LOCK:
        if len(GUEST_BLOGS) >= MAX_GUEST_POSTS:
            raise FormError("The story limit has been reached.")
        GUEST_BLOGS.insert(0, entry)
        GUEST_PHOTOS.update(zip(photo_paths, photos))
    return key


def add_discussion(entries, record_id, fields, review=False):
    name = valid_text(fields, "name", "Your name", 80)
    text = valid_text(fields, "text", "Your review" if review else "Your comment", 1600)
    item = {"id": record_id, "name": name, "text": text}
    if review:
        stars = fields.get("stars", "")
        if stars not in {"1", "2", "3", "4", "5"}:
            raise FormError("Choose a rating from one to five stars.")
        item["stars"] = int(stars)
    with GUEST_LOCK:
        if len(entries) >= MAX_DISCUSSION_ENTRIES:
            raise FormError("The discussion limit has been reached.")
        entries.append(item)


def serve_asset(path, start, method):
    if method not in {"GET", "HEAD"}:
        return response(start, 405, headers=[("Allow", "GET, HEAD")])
    if path.startswith("/guest-photo/"):
        photo = GUEST_PHOTOS.get(path)
        if not photo:
            return response(start, 404)
        kind, body = photo
        headers = [("Content-Type", kind), ("Cache-Control", "no-store")]
    else:
        file = (PUBLIC / path.lstrip("/")).resolve()
        if not file.is_relative_to(PUBLIC / "assets") or not file.is_file():
            return response(start, 404)
        kind = mimetypes.guess_type(file.name)[0] or "application/octet-stream"
        body = file.read_bytes()
        headers = [("Content-Type", kind), ("Cache-Control", "public, max-age=86400")]
    return response(start, 200, b"" if method == "HEAD" else body, headers)


def safe_return(value):
    # The currency switch may only return to a page on this site.
    if value.startswith("/") and not value.startswith("//") and not any(char in value for char in "\\\r\n"):
        return value
    return "/"


def app(environ, start):
    path = environ.get("PATH_INFO", "/").rstrip("/") or "/"
    method = environ.get("REQUEST_METHOD", "GET")
    raw_query = environ.get("QUERY_STRING", "")
    try:
        query = parse_qs(raw_query, max_num_fields=50)
    except ValueError:
        return response(start, 400, b"Too many search filters.")
    if path == "/packages" or path.startswith("/packages/"):
        if query.pop("flight", None) is not None:
            raw_query = urlencode(query, doseq=True)
    return_url = path + ("?" + raw_query if raw_query else "")
    currency = preferred_currency(environ)
    status = 200
    if path.startswith(("/assets/", "/guest-photo/")):
        return serve_asset(path, start, method)
    if path == "/currency" and method == "POST":
        try:
            values, _ = form_data(environ)
        except FormError:
            return redirect(start, "/")
        code = "PKR" if values.get("currency") == "PKR" else "USD"
        secure = "; Secure" if environ.get("wsgi.url_scheme") == "https" or environ.get("HTTP_X_FORWARDED_PROTO") == "https" else ""
        return redirect(start, safe_return(values.get("return", "/")),
                        [("Set-Cookie", f"currency={code}; Path=/; Max-Age=31536000; SameSite=Lax; HttpOnly{secure}")])
    if method not in {"GET", "HEAD", "POST"}:
        return response(start, 405, headers=[("Allow", "GET, HEAD, POST")])
    if path == "/" and method != "POST":
        title, body = "Find your next safar", views.home(currency, GUEST_REVIEWS + REVIEWS, BLOGS)
    elif path == "/packages" and method != "POST":
        title, body = "Packages", views.catalog_page(query, currency, GUEST_REVIEWS + REVIEWS)
    elif path.startswith("/packages/") and (package := PACKAGES_BY_ID.get(path.removeprefix("/packages/"))):
        title = package["title"]
        form = {}
        message = "Review posted." if query.get("review") == ["posted"] else ""
        if method == "POST":
            try:
                form, _ = form_data(environ)
                add_discussion(GUEST_REVIEWS, package["id"], form, True)
                return redirect(start, path + "?review=posted#reviews")
            except FormError as error:
                status, message = 422, str(error)
        body = views.package_page(package, currency, GUEST_REVIEWS + REVIEWS, form, message, status == 422)
    elif path == "/blogs" and method != "POST":
        title, body = "Travel blogs", views.blogs_page(GUEST_BLOGS + BLOGS)
    elif path == "/blogs/write":
        title, form, message = "Write a blog", {}, ""
        if method == "POST":
            try:
                form, photos = form_data(environ)
                story_id = publish_story(form, photos)
                return redirect(start, f"/blogs/{story_id}?story=published")
            except FormError as error:
                status, message = 422, str(error)
        body = views.write_page(form, message, status == 422)
    elif path.startswith("/blogs/") and (blog := next(
        (row for row in GUEST_BLOGS + BLOGS if row["id"] == path.removeprefix("/blogs/")), None
    )):
        title, form = blog["title"], {}
        message = ("Published." if query.get("story") == ["published"] else
                   "Comment posted." if query.get("comment") == ["posted"] else "")
        if method == "POST":
            try:
                form, _ = form_data(environ)
                add_discussion(GUEST_COMMENTS, blog["id"], form)
                return redirect(start, path + "?comment=posted#comments")
            except FormError as error:
                status, message = 422, str(error)
        body = views.story_page(blog, GUEST_COMMENTS + COMMENTS, form, message, status == 422)
    elif path == "/consultancy":
        title = "Consultancy"
        package = PACKAGES_BY_ID.get(query.get("package", [""])[0])
        fields, message, draft = {}, "", ""
        if method == "POST":
            if not CONSULTANCY_EMAIL or FORMSPREE_ID:
                return response(start, 405, headers=[("Allow", "GET, HEAD")])
            try:
                fields, _ = form_data(environ)
                draft = consultancy_email_draft(fields, package)
            except FormError as error:
                status, message = 422, str(error)
        body = views.consultancy(currency, package, fields, message, draft)
    elif path == "/about" and method != "POST":
        return redirect(start, "/#about")
    else:
        status = 404
        title = "Page not found"
        body = views.TEMPLATES["not-found"].template
    html = views.layout(title, body, path, currency, return_url).encode()
    return response(start, status, b"" if method == "HEAD" else html,
                    [("Content-Type", "text/html; charset=utf-8"), ("Cache-Control", "no-store")])


if __name__ == "__main__":
    with make_server("127.0.0.1", 8000, app) as server:
        print("Safarnama is running at http://127.0.0.1:8000", flush=True)
        server.serve_forever()
