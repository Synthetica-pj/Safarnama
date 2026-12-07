# Safarnama

Safarnama is a university demo for comparing 60 travel packages across ten countries. It runs on plain Python, HTML, CSS and small browser scripts. The Python entry point uses the standard WSGI interface.

## Run locally

From the Safarnama folder, run `python3 app.py` and open `http://127.0.0.1:8000`. Run `python3 scripts/check_catalog.py` to check package counts, budget tiers, route points and examples of filter combinations that return no results.

## Make a change

The supplied Hunza Valley Classic record is PK1 in `data/catalog.py`. Its price is 600 USD for seven days. `catalog.py` uses the daily cost to place it in a country-relative budget tier. `views.py` reads the same record for the catalog card and the detail page. To change a map coordinate or a stop note, open `data/routes.py`. All six sample blogs share one page, with briefs and discussions in `data/seed.py` and article text and photo credits in `data/stories.py`.

## Vercel configuration

- `USD_TO_PKR` is optional. It overrides the default indicative selling rate of 276.4990 PKR per USD from the [State Bank of Pakistan on 4 December 2026](https://www.sbp.org.pk/assets/document/weighted-average-customer-exchange-rates-04-Decemeber-2026.pdf).
- `FORMSPREE_ID` enables the inquiry form after the owner sets up the destination inbox.
- New blog posts, reviews, photos and comments live in one temporary worker’s memory. Seed content ships with every instance.
- Route points and flight examples are planning data. The site uses illustrative departure dates and times. Travelers should check with the carrier. Unverified checkpoint durations and spending appear as TBD.
- Photo credits and license links are available at `/credits`.
