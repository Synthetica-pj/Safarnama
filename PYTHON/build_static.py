"""Prepare the finished pages and assets that Vercel serves directly."""

from shutil import copytree
from string import Template

from PYTHON.site_paths import (
    BLOG_ARTICLES, CSS_FOLDER, GENERATED_SITE, HTML_PAGES, IMAGE_FOLDER,
    JAVASCRIPT_FOLDER, PACKAGE_PAGES,
)


def export_page(source_file, destination, include_live_content=False):
    page_template = Template(source_file.read_text(encoding="utf-8"))
    # Live reviews, messages, and form values start empty on each static page.
    placeholders = {}
    for match in Template.pattern.finditer(page_template.template):
        name = match.group("named") or match.group("braced")
        if name:
            placeholders[name] = ""
    html = page_template.substitute(placeholders)
    if include_live_content:
        script = '    <script defer src="/assets/visitor-content.js?v=2"></script>\n'
        html = html.replace("</head>", script + "</head>", 1)
    output_file = GENERATED_SITE / destination
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(html, encoding="utf-8")


def build():
    # The browser still finds stylesheets, scripts, and pictures under /assets/.
    published_assets = GENERATED_SITE / "assets"
    copytree(CSS_FOLDER, published_assets, dirs_exist_ok=True)
    copytree(JAVASCRIPT_FOLDER, published_assets, dirs_exist_ok=True)
    copytree(IMAGE_FOLDER, published_assets / "images", dirs_exist_ok=True)

    export_page(HTML_PAGES / "home.html", "index.html", include_live_content=True)
    export_page(HTML_PAGES / "packages/catalog.html", "packages.html", include_live_content=True)
    export_page(HTML_PAGES / "blogs/blog-list.html", "blogs.html", include_live_content=True)
    export_page(HTML_PAGES / "blogs/write-blog.html", "blogs/write.html")
    export_page(HTML_PAGES / "consultancy/consultancy.html", "consultancy.html")
    export_page(HTML_PAGES / "errors/not-found.html", "404.html")
    for trip_file in sorted(PACKAGE_PAGES.glob("*.html")):
        export_page(trip_file, f"packages/{trip_file.stem.upper()}.html", include_live_content=True)
    for article_file in sorted(BLOG_ARTICLES.glob("blog-*.html")):
        article_id = article_file.stem.removeprefix("blog-")
        export_page(article_file, f"blogs/{article_id}.html", include_live_content=True)


if __name__ == "__main__":
    build()
