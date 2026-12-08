# Safarnama

Safarnama is a university demo for comparing 60 travel packages across ten countries. It runs on plain Python, HTML, CSS and small browser scripts. The Python entry point uses the standard WSGI interface.

## Run locally

From the Safarnama folder, run `python3 app.py` and open `http://127.0.0.1:8000`. Run `python3 scripts/check_catalog.py` to check package counts, budget tiers, route points and examples of filter combinations that return no results.

## Make a change

The Hunza Valley Classic record is PK1 in `data/catalog.py`. `catalog.py` applies the 30% reduction to the base estimate and the guide allowance, bringing the seven-day package to $518 per person. It places each package in a country-relative budget tier using the discounted daily cost. Open `/packages/PK1#stop-PK1-4` for Attabad Lake, the fourth checkpoint. It shows the lake visit, the onward leg to Passu and details to confirm before leaving.

Edit page layouts in `templates/` and styling in `public/assets/style.css`. Python supplies the catalog, prices and form handling. Pakistan's daily plans are part of its checkpoint text in `data/pakistan_itineraries.py`. Edit the other daily plans in `data/daily_plans.py` and their onward travel and booking checks in `data/route_legs.py` and the country itinerary files. Map coordinates and source lookups live in `data/routes.py`. Built-in articles live in `data/stories.py`.

The site serves pre-rendered PNG maps with numbered checkpoints. Solid lines follow road geometry from OSRM and OpenStreetMap. Dashed lines mark other connections or stretches without verified road geometry. The geographic background uses Natural Earth. [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap copyright](https://www.openstreetmap.org/copyright) · [OSRM routing service](https://routing.openstreetmap.de/about.html)

To regenerate a map, run `python3 scripts/draw_route_maps.py JP2` with `rsvg-convert` installed. Omit the package ID to export the full catalog. The script downloads the source geography when needed, waits between routing requests and caches both sources. Browsing the finished maps requires no routing service.

## Vercel configuration

- The approved demo rate is 276.4990 PKR per USD. The optional `USD_TO_PKR` setting can override it. [State Bank of Pakistan rate used for the demo, 4 December 2026](https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf)
- Set `FORMSPREE_ID` to the ID of a verified Formspree form for direct inquiry delivery. To prepare drafts for visitors to send from their own email apps, set `CONSULTANCY_EMAIL` instead. Configure the address outside the repository.
- New blog posts, reviews, photos and comments live in one temporary worker’s memory. The built-in articles, reviews and comments ship with every instance. Ratings use visitor submissions.
- Route points and daily plans are planning data. Unverified checkpoint durations and spending appear as TBD.
- Destination photo captions name the photographer and location. Photographer links open the original source, with license details.
