"""Source folders and the location of the generated site."""

from pathlib import Path


PROJECT_FOLDER = Path(__file__).resolve().parents[1]
HTML_PAGES = PROJECT_FOLDER / "HTML" / "pages"
HTML_COMPONENTS = PROJECT_FOLDER / "HTML" / "components"
PACKAGE_PAGES = HTML_PAGES / "packages" / "trips"
BLOG_ARTICLES = HTML_PAGES / "blogs" / "articles"
CSS_FOLDER = PROJECT_FOLDER / "CSS"
JAVASCRIPT_FOLDER = PROJECT_FOLDER / "JS"
IMAGE_FOLDER = PROJECT_FOLDER / "ASSETS" / "images"
GENERATED_SITE = PROJECT_FOLDER / "ASSETS" / "generated-site"


def local_asset_file(url_path):
    """Map an /assets/ URL to its source file for the local preview."""
    asset_name = url_path.removeprefix("/assets/")
    if asset_name.startswith("images/"):
        folder = IMAGE_FOLDER
        asset_name = asset_name.removeprefix("images/")
    else:
        folder = {".css": CSS_FOLDER, ".js": JAVASCRIPT_FOLDER}.get(Path(asset_name).suffix)
        if folder is None:
            return None

    file_path = (folder / asset_name).resolve()
    if file_path.is_relative_to(folder) and file_path.is_file():
        return file_path
    return None
