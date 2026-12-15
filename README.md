# Safarnama

Safarnama is a university travel-planning project with 60 packages across ten countries. It uses plain HTML, CSS, Python, and a small browser script. The Python standard library runs the site without a separate install step.

## Run locally

From the Safarnama folder, run `python3 app.py` and open [the local site](http://127.0.0.1:8000). Run `python3 scripts/check_catalog.py` to check the package data, filters, itineraries, and image files.

## Where to make changes

| To change | Open |
| --- | --- |
| A page’s layout or wording | `templates/pages/` |
| A card, form, or other repeating piece | `templates/parts/` |
| Navigation, footer, and shared page frame | `templates/layout.html` |
| Colors, spacing, and responsive layout | `public/assets/style.css` |
| Which part of a photo is visible | `public/assets/photo-framing.css` |
| Package names, lengths, and base prices | `data/catalog.py` |
| Reusable cover filenames and alternative text | `data/package_photos.py` |
| Package photo credits and map image links | `templates/package-headers/` |
| Built-in story covers and photo credits | `templates/parts/photos/` |
| Built-in blog article text | `templates/articles/` |
| Blog titles and built-in reviews and comments | `data/seed.py` and `data/profile_reviews.py` |
| Package descriptions, day plans, onward travel and budget notes | `templates/itineraries/` |
| Checkpoint names, source links and published admission fees | `templates/itineraries/` |
| Filters and currency switching | `public/assets/catalog-filters.js` and `public/assets/currency.js` |

The two image folders are `public/assets/images/` for images the site uses and `unused-images/` for older images you can reuse. To swap a package cover, put the image in `public/assets/images/photos/`, update its record in `data/package_photos.py`, and restart the local site. Photo crops use the image’s filename in CSS.

An HTML placeholder such as `$title` is filled by `views.py`. The catalog logic in `catalog.py` calculates the base dollar estimates and budget tiers. JavaScript filters the displayed cards from the URL and converts prices into the selected currency. The browser remembers each visitor’s currency choice. `app.py` handles page requests and form submissions. `public/assets/main.js` handles saving likes, sharing links, and resizing uploaded blog photos.

Each package has one itinerary file named after its lowercase package ID, such as `templates/itineraries/pk1.html`. Edit the text in the `<p>` tags to change the description, day plan, onward travel advice or confirmation notes. Keep `<strong>` around day labels and keep `$land_cost` where the site displays the current package estimate. Restart the local server to load template edits.

The site serves pre-rendered PNG maps with numbered checkpoints. Solid lines follow road geometry from OSRM and OpenStreetMap. Dashed lines mark other connections or stretches without verified road geometry. The geographic background uses Natural Earth. [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap copyright](https://www.openstreetmap.org/copyright) · [OSRM routing service](https://routing.openstreetmap.de/about.html)

The finished maps are in `public/assets/images/route-maps/`. Each PNG is named after its package ID in lowercase, such as `jp2.png`.

## Vercel configuration

- The default exchange rate is 276.4990 PKR per USD. The optional `USD_TO_PKR` setting can override it. [State Bank of Pakistan rate, 4 December 2026](https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf)
- Set `CONSULTANCY_EMAIL` outside the repository to choose who receives consultancy inquiries. The form prepares a draft addressed to this inbox. The visitor opens the draft in their email app and presses Send.
- New blog posts, reviews, photos and comments live in one temporary worker’s memory. The built-in articles, reviews and comments ship with every instance. Ratings use visitor submissions.
- Route points and daily plans are planning data. Unverified checkpoint durations and spending appear as TBD.
- Destination photo captions name the photographer and location when known. Photographer links open the original source, with license details.
