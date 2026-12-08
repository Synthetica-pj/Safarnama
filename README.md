# Safarnama

Safarnama is a university demo for comparing 60 travel packages across ten countries. It runs on plain Python, HTML, CSS and small browser scripts. The Python entry point uses the standard WSGI interface.

## Run locally

From the Safarnama folder, run `python3 app.py` and open `http://127.0.0.1:8000`. Run `python3 scripts/check_catalog.py` to check package counts, budget tiers, route points and examples of filter combinations that return no results.

## Make a change

The supplied Hunza Valley Classic record is PK1 in `data/catalog.py`. Its seven-day base estimate is $600. Guided packages add the demo allowance in `settings.py`, which brings PK1 to $740 per person. `catalog.py` uses the total daily cost to place each package in a country-relative budget tier. Open `/packages/PK1#stop-PK1-4` for Attabad Lake, the fourth route point when the arrival airport is counted as stop 1. The detail page shows the onward leg, linked evidence, and labeled sample reviews.

Edit page layouts in `templates/` and styling in `public/assets/style.css`. Python supplies the catalog, prices, and form handling. Edit daily plans in `data/daily_plans.py`, checkpoint evidence and coordinates in `data/routes.py`, and the sample articles in `data/stories.py`.

The site serves pre-rendered PNG maps with numbered checkpoints. Solid lines follow road geometry from OSRM and OpenStreetMap. Dashed lines mark other connections or stretches without verified road geometry. The geographic background uses Natural Earth. [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap copyright](https://www.openstreetmap.org/copyright) · [OSRM routing service](https://routing.openstreetmap.de/about.html)

To regenerate a map, run `python3 scripts/draw_route_maps.py JP2` with `rsvg-convert` installed. Omit the package ID to export the full catalog. The script downloads the source geography when needed, waits between routing requests and caches both sources. Browsing the finished maps requires no routing service.

## Vercel configuration

- The approved demo rate is 276.4990 PKR per USD. The optional `USD_TO_PKR` setting can override it. [State Bank of Pakistan rate used for the demo, 4 December 2026](https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf)
- `FORMSPREE_ID` enables the inquiry form after the owner sets up the destination inbox.
- New blog posts, reviews, photos and comments live in one temporary worker’s memory. Seed content ships with every instance.
- Route points and daily plans are planning data. Unverified checkpoint durations and spending appear as TBD.
- Destination photo captions name the photographer and location. Photographer links open the original source, with license details.
