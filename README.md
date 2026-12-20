# Safarnama

Safarnama is a university travel-planning project with 60 packages across ten countries. It uses HTML, CSS, JavaScript, and Python 3.11 or newer. The local site runs with the Python standard library.

## Run locally

From the Safarnama folder, run `python3 -m PYTHON.app` and open [the local site](http://127.0.0.1:8000). Restart the server after editing Python or HTML.

## Project folders

| Folder | What it contains |
| --- | --- |
| `HTML` | Complete pages by feature, plus reusable sections in `components/`. |
| `CSS` | `style.css` for the site layout and `photo-framing.css` for choosing which part of a photo is visible. |
| `JS` | Browser features such as filters, currencies, printing, and email drafts. |
| `PYTHON` | The local server, visitor submissions, HTML rendering, and the deployment build. |
| `ASSETS` | Photos, route maps, and the generated site. `unused-images/` is a local photo archive. |


Catalog cards use plain words in their `data-` attributes, for example `data-theme="Nature Culture"`, `data-pace="Relaxed"` and `data-group="Friends Group"`. Each filter checkbox in `catalog.html` has the same word as its `value`, so when you add a new word, add it to both places. Pages also have short comments such as `<!-- PRICE BOX -->` that explain each part.


Browsers keep CSS and JS files for a while. Every page links them like `/assets/style.css?v=7`. After you edit a CSS or JS file, change that number (for example to `v=8`) in the pages, or press Ctrl+Shift+R in the browser, so you do not keep seeing the old file.

## Where to make changes

| To change | Open |
| --- | --- |
| Homepage, featured trips, and featured blogs | `HTML/pages/home.html` |
| Catalog cards, filters, and prices | `HTML/pages/packages/catalog.html` |
| Trip summaries, itineraries, and built-in reviews | `HTML/pages/packages/trips/` |
| Blog listing, writing form, and built-in articles | `HTML/pages/blogs/` |
| Guest article layout and paragraph markup | `HTML/pages/blogs/guest-article.html` and `HTML/components/blogs/` |
| Consultancy form and its email recipient and labels | `HTML/pages/consultancy/consultancy.html` |
| Navigation and footer | Each complete page under `HTML/pages/` |
| Guest blog cards, rating labels, and form messages | `HTML/components/` |
| Colors, spacing, and responsive layout | `CSS/style.css` |
| Which part of a photo is visible | Edit the rule for that photo's filename in `CSS/photo-framing.css` |
| Filters, currency switching, printing, and sharing | `JS/catalog-filters.js`, `JS/currency.js`, and `JS/site.js` |
| Form submissions and guest photo handling | `PYTHON/app.py` |

To swap a package cover, put the image in `ASSETS/images/photos/` and update the catalog card and package page. Update the homepage too if it features that package. The HTML points to the browser path `/assets/images/photos/`. Photo-specific crop rules match the filename in `CSS/photo-framing.css`.

To update a trip estimate, edit the card and the summary and itinerary on its package page. Prices are written in USD. Keep the dollar text and the numeric `data-price-amount` value in sync. The site converts it to PKR using the one number at the top of `JS/currency.js`. Update `data-land-usd` on the card for the daily budget filter. On guided trips, the guide allowance uses the trip total in `data-price-amount` and the base estimate in `data-price-subtract` so the breakdown adds up after currency rounding. To change a budget tier, update the card’s `data-budget` and the visible label on the card and in the trip summary.

Each package has one complete detail page named after its lowercase package ID. For example, `/packages/PK1` opens Hunza Valley Classic, whose source page is `HTML/pages/packages/trips/pk1.html`. The consultancy script reads that page’s title and destination metadata to fill in the trip details when someone clicks **Plan this trip**. Keep `<strong>` around day labels in the itinerary.

Built-in reviews and comments are saved in their pages. Visitor entries appear above them. If you change a built-in star rating, update the card’s score and count in the catalog and on the homepage if it features that package. Guest posts accept one JPG or PNG cover photo. JavaScript applies the 1 MB limit before submission. Python checks the file count and type. The exchange rate in `JS/currency.js` is 276.4990 PKR per USD. [State Bank of Pakistan rate, 4 December 2026](https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf)

The site serves pre-rendered PNG maps with numbered checkpoints. Solid lines follow road geometry from OSRM and OpenStreetMap. Dashed lines mark other connections or stretches without verified road geometry. The geographic background uses Natural Earth. [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap copyright](https://www.openstreetmap.org/copyright) · [OSRM routing service](https://routing.openstreetmap.de/about.html)

The finished maps are in `ASSETS/images/route-maps/`. Each PNG is named after its package ID in lowercase, such as `jp2.png`.

## Vercel configuration

- Vercel runs `python3 -m PYTHON.build_static` and serves the resulting pages and assets from `ASSETS/generated-site/`. The build uses the same public page addresses as the local server. Edit the source folders and rerun the build to refresh the generated files.
- `PYTHON/app.py` handles submissions, guest articles and their uploaded photos, and the latest reviews and comments. `JS/visitor-content.js` fills the HTML sections marked `data-visitor-content`.
- `JS/consultancy.js` prepares a draft in the browser using the recipient and fields marked `data-draft-label` in the form HTML. The visitor opens it in their email app and presses Send.
- New blog posts, reviews, photos and comments live in one temporary worker’s memory. The built-in articles, reviews and comments ship with every instance. The catalog displays visitor ratings as soon as a package receives a review.
- Route points and daily plans are planning data. Unverified checkpoint durations and spending appear as TBD.
- Destination photo captions name the photographer and location when known. Photographer links open the original source, with license details.
