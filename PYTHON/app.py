"""Run Safarnama locally and handle web requests on Vercel."""

import json
import mimetypes
import re
from email import policy
from email.parser import BytesParser
from http import HTTPStatus
from threading import Lock
from urllib.parse import parse_qs
from uuid import uuid4
from wsgiref.simple_server import make_server

from PYTHON import chat, render_pages
from PYTHON.site_paths import local_asset_file


# Visitor submissions live in memory for as long as this server is running.
GUEST_BLOGS = []
GUEST_PHOTOS = {}
GUEST_REVIEWS = []
GUEST_COMMENTS = []
GUEST_LOCK = Lock()
MAX_DISCUSSION_ENTRIES = 300
MAX_GUEST_POSTS = 16
BLOCKED_WORDS = {"spam", "scam"}


class FormError(ValueError):
    pass


def response(start_response, status, body=b"", headers=()):
    response_headers = [
        *headers,
        ("X-Content-Type-Options", "nosniff"),
        ("Referrer-Policy", "strict-origin-when-cross-origin"),
        ("Content-Length", str(len(body))),
    ]
    start_response(f"{status} {HTTPStatus(status).phrase}", response_headers)
    return [body]


def redirect(start, path, headers=()):
    return response(start, 303, headers=[("Location", path), *headers])


def form_data(environ):
    """Read text fields and any uploaded photos from a browser form."""
    try:
        content_length = int(environ.get("CONTENT_LENGTH") or "0")
    except ValueError:
        raise FormError("The form size is invalid.") from None
    if content_length < 1:
        raise FormError("Complete the required fields.")
    content_type = environ.get("CONTENT_TYPE", "")
    body = environ["wsgi.input"].read(content_length)
    if content_type.startswith("application/x-www-form-urlencoded"):
        try:
            form = parse_qs(body.decode("utf-8"), keep_blank_values=True)
        except ValueError:
            raise FormError("The form could not be read.") from None
        return {name: values[0].strip() for name, values in form.items()}, []
    if not content_type.startswith("multipart/form-data") or "\r" in content_type or "\n" in content_type:
        raise FormError("The form format is unsupported.")

    # The email parser can read the same multipart format used by file uploads.
    upload_headers = f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode()
    upload = BytesParser(policy=policy.default).parsebytes(upload_headers + body)
    if not upload.is_multipart() or upload.defects:
        raise FormError("The photo form could not be read.")

    fields = {}
    photos = []
    for part in upload.iter_parts():
        if part.is_multipart():
            raise FormError("The photo form could not be read.")
        field_name = part.get_param("name", header="content-disposition")
        field_bytes = part.get_payload(decode=True) or b""
        if field_name == "photos":
            if part.get_filename():
                photos.append((part.get_content_type(), field_bytes))
        elif field_name and field_name not in fields:
            fields[field_name] = field_bytes.decode("utf-8", errors="replace").strip()
    return fields, photos


def checked_text(values, field, label):
    value = values.get(field, "")
    words = set(re.findall(r"[a-z]+", value.casefold()))
    if words.intersection(BLOCKED_WORDS):
        raise FormError(f"Remove the blocked wording in {label.lower()} and try again.")
    return value


def read_cover_photo(photos):
    """Check the file signature before serving it as a JPG or PNG."""
    if len(photos) != 1:
        raise FormError("Choose one cover photo.")
    content_type, photo_bytes = photos[0]
    is_png = photo_bytes.startswith(b"\x89PNG\r\n\x1a\n") and photo_bytes.endswith(b"IEND\xaeB`\x82")
    is_jpeg = photo_bytes.startswith(b"\xff\xd8\xff") and photo_bytes.endswith(b"\xff\xd9")
    if not ((content_type == "image/jpeg" and is_jpeg) or (content_type == "image/png" and is_png)):
        raise FormError("Choose a valid JPG or PNG image.")
    return content_type, photo_bytes


def publish_story(fields, photos):
    name = checked_text(fields, "name", "Your name")
    title = checked_text(fields, "title", "A title")
    story_text = checked_text(fields, "text", "Your story")
    cover_photo = read_cover_photo(photos)
    country = fields.get("country", "")
    story_id = uuid4().hex[:16]
    photo_path = f"/guest-photo/{story_id}/0"
    blog = {
        "id": story_id,
        "name": name,
        "title": title,
        "country": country if country in render_pages.BLOG_COUNTRIES else "Travel story",
        "summary": story_text[:155] + ("…" if len(story_text) > 155 else ""),
        "paragraphs": [line for line in story_text.splitlines() if line.strip()],
        "cover_photo": photo_path,
    }
    with GUEST_LOCK:
        if len(GUEST_BLOGS) >= MAX_GUEST_POSTS:
            raise FormError("The story limit has been reached.")
        GUEST_BLOGS.insert(0, blog)
        GUEST_PHOTOS[photo_path] = cover_photo
    return story_id


def save_discussion_entry(entries, record_id, fields, is_review=False):
    name = checked_text(fields, "name", "Your name")
    text = checked_text(fields, "text", "Your review" if is_review else "Your comment")
    entry = {"id": record_id, "name": name, "text": text}
    if is_review:
        try:
            stars = int(fields.get("stars", ""))
        except ValueError:
            raise FormError("Choose a star rating.") from None
        # Keep stored ratings on the one-to-five star scale.
        entry["stars"] = max(1, min(5, stars))
    with GUEST_LOCK:
        if len(entries) >= MAX_DISCUSSION_ENTRIES:
            raise FormError("The discussion limit has been reached.")
        entries.append(entry)


def serve_asset(path, start, method):
    """Serve public assets and temporary photos uploaded with a blog post."""
    if method not in {"GET", "HEAD"}:
        return response(start, 405, headers=[("Allow", "GET, HEAD")])
    if path.startswith("/guest-photo/"):
        photo = GUEST_PHOTOS.get(path)
        if not photo:
            return response(start, 404)
        kind, body = photo
        headers = [("Content-Type", kind), ("Cache-Control", "no-store")]
    else:
        asset_file = local_asset_file(path)
        if asset_file is None:
            return response(start, 404)
        kind = mimetypes.guess_type(asset_file.name)[0] or "application/octet-stream"
        body = asset_file.read_bytes()
        headers = [("Content-Type", kind), ("Cache-Control", "public, max-age=86400")]
    return response(start, 200, b"" if method == "HEAD" else body, headers)


def find_blog(blog_id):
    if blog_id in render_pages.BUILT_IN_BLOG_IDS:
        return {"id": blog_id}
    return next((blog for blog in GUEST_BLOGS if blog["id"] == blog_id), None)


def visitor_content(query):
    """Supply live sections for pages that Vercel serves as static HTML."""
    page = query.get("page", [""])[0].rstrip("/") or "/"
    if page in {"/", "/packages"}:
        return {"ratings": render_pages.card_ratings(GUEST_REVIEWS)}
    if page == "/blogs":
        return {"guest-cards": render_pages.guest_cards(GUEST_BLOGS)}
    if page.startswith("/packages/") and (package_id := page.removeprefix("/packages/")) in render_pages.PACKAGE_IDS:
        content = render_pages.package_activity(package_id, GUEST_REVIEWS)
        if query.get("review") == ["posted"]:
            content["message"] = render_pages.flash("Review posted.")
        return content
    if page.startswith("/blogs/") and (blog_id := page.removeprefix("/blogs/")) in render_pages.BUILT_IN_BLOG_IDS:
        content = {"comments": render_pages.blog_comments(blog_id, GUEST_COMMENTS)}
        if query.get("comment") == ["posted"]:
            content["message"] = render_pages.flash("Comment posted.")
        return content
    return {}


def app(environ, start):
    """Choose the page or form action for the requested URL."""
    path = environ.get("PATH_INFO", "/").rstrip("/") or "/"
    method = environ.get("REQUEST_METHOD", "GET")
    raw_query = environ.get("QUERY_STRING", "")
    try:
        query = parse_qs(raw_query, max_num_fields=50)
    except ValueError:
        return response(start, 400, b"Too many search filters.")
    status = 200
    if path.startswith(("/assets/", "/guest-photo/")):
        return serve_asset(path, start, method)
    if method not in {"GET", "HEAD", "POST"}:
        return response(start, 405, headers=[("Allow", "GET, HEAD, POST")])
    if path == "/api/chat":
        if method != "POST":
            return response(start, 405, headers=[("Allow", "POST")])
        status, payload = chat.answer(environ)
        return response(start, status, json.dumps(payload).encode(),
                        [("Content-Type", "application/json"), ("Cache-Control", "no-store")])
    if path == "/api/visitor-content":
        if method == "POST":
            return response(start, 405, headers=[("Allow", "GET, HEAD")])
        payload = b"" if method == "HEAD" else json.dumps(visitor_content(query)).encode()
        return response(start, 200, payload, [("Content-Type", "application/json"), ("Cache-Control", "no-store")])
    if path == "/" and method != "POST":
        body = render_pages.package_listing("home", GUEST_REVIEWS)
    elif path == "/packages" and method != "POST":
        body = render_pages.package_listing("catalog", GUEST_REVIEWS)
    elif path.startswith("/packages/") and (package_id := path.removeprefix("/packages/")) in render_pages.PACKAGE_IDS:
        form = {}
        message = "Review posted." if query.get("review") == ["posted"] else ""
        if method == "POST":
            try:
                form, _ = form_data(environ)
                save_discussion_entry(GUEST_REVIEWS, package_id, form, is_review=True)
                return redirect(start, path + "?review=posted#reviews")
            except FormError as error:
                status, message = 422, str(error)
        body = render_pages.package_page(package_id, GUEST_REVIEWS, form, message, status == 422)
    elif path == "/blogs" and method != "POST":
        body = render_pages.blogs_page(GUEST_BLOGS)
    elif path == "/blogs/write":
        form, message = {}, ""
        if method == "POST":
            try:
                form, photos = form_data(environ)
                story_id = publish_story(form, photos)
                return redirect(start, f"/blogs/{story_id}?story=published")
            except FormError as error:
                status, message = 422, str(error)
        body = render_pages.write_page(form, message, status == 422)
    elif path.startswith("/blogs/") and (blog := find_blog(path.removeprefix("/blogs/"))):
        form = {}
        message = ("Published." if query.get("story") == ["published"] else
                   "Comment posted." if query.get("comment") == ["posted"] else "")
        if method == "POST":
            try:
                form, _ = form_data(environ)
                save_discussion_entry(GUEST_COMMENTS, blog["id"], form)
                return redirect(start, path + "?comment=posted#comments")
            except FormError as error:
                status, message = 422, str(error)
        body = render_pages.story_page(blog, GUEST_COMMENTS, form, message, status == 422)
    elif path == "/consultancy":
        if method == "POST":
            return response(start, 405, headers=[("Allow", "GET, HEAD")])
        body = render_pages.render_template("consultancy")
    elif path == "/about" and method != "POST":
        return redirect(start, "/#about")
    else:
        status = 404
        body = render_pages.render_template("not-found")
    return response(start, status, b"" if method == "HEAD" else body.encode(),
                    [("Content-Type", "text/html; charset=utf-8"), ("Cache-Control", "no-store")])


if __name__ == "__main__":
    with make_server("127.0.0.1", 8000, app) as server:
        print("Safarnama is running at http://127.0.0.1:8000", flush=True)
        server.serve_forever()
