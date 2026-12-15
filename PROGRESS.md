# Safarnama progress

The [README](README.md) describes the current folder layout and local startup command. The entries below record earlier project milestones.

## Homepage and catalog refinements · 8 December 2026

- Put the gold star, score and review count on one line in package cards. Built-in discussion counts vary by package and article within the 2–10 range. Visitor posts retain their own entries.
- Matched the home shortcuts to the white trip finder, removed the floating Hunza card and replaced the About photo with route and country totals.
- Reworked the filters into a fully expanded panel with no inner scrollbar. Verified the layout and filter submission at seven desktop, tablet and phone viewport sizes. Preserved the local visitor article and uploaded photo during the preview refresh.

## Checkpoint itinerary rollout · 8 December 2026

- Moved the other 54 packages into the checkpoint layout. All 60 packages now show their daily plans, onward travel and booking checks together. Day references are bold and the route map keeps its numbered links.
- Shortened the review and comment attribution to “Safarnama profiles” and reduced the homepage Hunza card from 320 px to 248 px.
- Verified all 689 itinerary days, 322 checkpoints, 262 onward connections and six built-in blog discussions. Checked three viewport widths and preserved the local visitor-written article and its uploaded photo during the preview refresh.

## Homepage shortcuts, discussions and consultancy · 8 December 2026

- Matched all six homepage shortcuts to the Ice background from the Safarnama palette.
- Restored 519 package reviews and 36 blog comments from earlier versions. Existing entries and the writing forms appear side by side on desktop and stack on phones. The restored entries have a Safarnama attribution, and package ratings use visitor submissions.
- The local consultancy form prepares a draft for the configured inbox. The visitor sends it from their email app.

## Pakistan itinerary layout preview · 8 December 2026

- Merged all 71 days from the six Pakistan packages into the numbered route checkpoints. The Islamabad return days and the Skardu recovery day are included under the corresponding onward journeys.
- Verified the full catalog and compared the standalone day-by-day sections on all 54 other packages with their previous renders.

## Pakistan checkpoints and catalog updates · 8 December 2026

- Completed the six Pakistan itineraries with 36 checkpoints and 30 linked onward legs. Each checkpoint has visitor-facing details to confirm, and the two long airport returns distinguish travel days from departure day.
- Applied the 30% reduction to all 60 per-person land estimates, including the guide allowance where applicable. Verified identical USD and PKR totals on catalog cards, trip summaries and budget boxes, with consistent rounding in the guide breakdown.
- Rewrote budget notes for travelers and kept source-backed checkpoint charges where available. Removed the empty review prompt. Articles use a Discussion heading with Safarnama prompts and visitor comments. Package ratings use visitor reviews.
- Verified the catalog, all package prices, all Pakistan checkpoints, all six articles and both submission forms on an isolated preview. Browser tests confirmed sticky, expanded filters and working submissions at four desktop and phone sizes.

## Homepage, filters, and wording · 8 December 2026

- Removed the floating Hunza card and caption from the homepage hero. Added Adventurous, Relaxed, and Moderate shortcuts opposite the interest links.
- The catalog filter panel stays expanded on desktop and phones and scrolls with the rest of the page. It contains destination, tour, group, length, budget, theme, and pace controls.
- Removed the old demonstration wording from the interface and kept fictional feedback and discussions under their own headings. Only visitor reviews affect ratings. Moved navigation, cards, discussion forms, and checkpoint markup into HTML templates.
- Verified all 60 packages and six blogs, tested the three pace filters and posting in an isolated process, and checked desktop and phone layouts. The existing local review was preserved when the preview refreshed.

## Geographic maps and homepage About section · 7 December 2026

- Removed the alternative package lists from catalog results and package details. Moved About us into the homepage with a Deosai photograph. The former URL redirects to the homepage section.
- Moved page-level markup into HTML templates. Python still supplies package data, pricing, filtering, and forms.
- Replaced all 60 schematic images with static geographic maps. Road data covers 230 of 262 itinerary legs. Dashed lines mark other connections and stretches without verified road geometry. [Natural Earth](https://www.naturalearthdata.com/) · [OpenStreetMap](https://www.openstreetmap.org/copyright) · [OSRM routing](https://routing.openstreetmap.de/about.html)
- Validated all 60 PNG files and package pages. Tested desktop and phone layouts, filtering, the About redirect, and the full-size map link. Refreshed the local preview and verified that its existing visitor review carried over.

## Package presentation and blog edits · 7 December 2026

- Removed the standalone credits page and flight picker. Destination photo captions show the photographer and location, with the source on the photographer’s name. Package pricing states that flights are excluded. Guided totals still itemize the guide allowance.
- The catalog filters stay in view on desktop and collapse above results at phone width. Restored the shorter checkpoint transfer notes and added 689 individual day descriptions across all 60 mapped itineraries.
- Expanded all six articles and added six labeled sample comments to each. Packages now have 519 labeled sample reviews in total, with five to ten per package.
- The catalog checker passed. Local request tests covered all package and blog pages, artwork, currency, filter results, and visitor review, comment and blog submissions. Browser checks confirmed the desktop sticky panel, mobile filter submission and the revised package and blog layouts.

## Catalog and package edits · 7 December 2026

- Replaced the eleven requested package covers and added a summit hikers photo to the consultancy page. The twelve locally bundled photos have source links and license credits.
- Moved the desktop catalog filters to the left and replaced the home page budget field with Solo, Friends and Group travel options. The catalog still offers budget filtering.
- Each package is now guided or self-guided. The former dual packages `PK4`, `SA3`, `SA6`, `MV3`, `IR3`, `MN4`, and `EG4` are guided. `JP2`, `JP4`, `TR2`, `TR5`, `UZ3`, and `CN3` are self-guided. Guided estimates add $20 per traveler per day to the original base amount. The package summary itemizes this demo allowance, and the daily totals determine the budget tiers. Actual guide quotes remain TBD.
- Added clearly labeled sample reviews with a stable count of 2–10 per package. Visitor reviews remain separate from the sample ratings. Expanded all 262 onward legs with pickup, connection, luggage or booking details appropriate to the route.
- Verified all 60 package pages, tour and group filters, guide totals in USD and PKR, 389 sample reviews, all onward notes, all twelve photos, and visitor review posting in an isolated WSGI process. Checked the left sidebar and guide breakdown in a desktop browser, plus the folded filters and hikers photo on a phone-width viewport.

## Phase 1 restart · Safarnama at dusk · 7 December 2026

The working site has one design for review. [The theme reference](theme.md) explains its photo treatment, color choices, and layout. The Phase 2 and 3 researched itineraries remain available in the redesign.

- Rebuilt the entry page around a generated Karakoram-inspired dusk scene, a compact trip finder, and a featured Hunza itinerary. Redid the catalog, package details, and consultancy. New conveniences include liked trips in catalog results, a printable itinerary, and a package link that pre-fills the inquiry form.
- Bundled 36 additional Wikimedia Commons images, bringing all 60 packages to one distinct place photo each. The files are at most 960 px on their longest side and under 200 KB. The site includes the creator, source page and license for each. The homepage illustration is identified separately.
- Added 60 original static route maps with numbered and named checkpoints and a marked return leg. Expanded the 36 packages awaiting full research with proposed overnight bases, stop activities, transfer considerations and costs to request. Those outlines leave dated availability and unverified charges as TBD.
- Passed the catalog checker and WSGI checks for all 60 pages, 322 checkpoints, 60 distinct JPEGs, 60 PNG maps, currency, flight selection, consultancy prefill and review validation and publishing. The desktop browser followed a selected flight to a package in PKR and opened its prefilled inquiry. Verified right-side filters and reviews on desktop, plus filter disclosure, stacked reviews and the consultancy form at phone width.
- The preview runs locally. Live delivery of the inquiry requires the owner's Formspree inbox configuration. The 36 planning outlines still need their itinerary research passes for current fares, admissions, operating schedules and any date-dependent access.

## Phase 3 · Maldives and Japan content · 7 December 2026

**Status.** Complete and verified in the local working project. The dated evidence still needed is listed below.

- Added six Maldives packages (`MV1`–`MV6`) and six Japan packages (`JP1`–`JP6`). All 65 checkpoints follow the catalog order and include day ranges, visit-time allowances or a published duration, a linked source and the next specific check. Airport routes preserve the catalog loops. Dated seats, fares and check-in windows are TBD. Confirm independent transfers for regional airports when using an illustrative flight card.
- Aligned the Baa Atoll and Addu City pins with Dharavandhoo Airport and Hithadhoo. The Japan itineraries use representative sites such as Tōdai-ji for Nara, Osaka Castle for Osaka, the Five Lakes Field House for Shiretoko, the Peace Memorial Museum for Hiroshima and Umi Jigoku for Beppu. North Malé Atoll and the South Ari reef area remain representative until the resort or excursion site is selected. [Dharavandhoo airport chart](https://stpublishrdataolprodac.blob.core.windows.net/api/297/AIRAC-AIP-AMDT-03-26.pdf#page=10) · [Shiretoko Five Lakes visitor facilities](https://www.goko.go.jp/multilingual_eng/access.html)
- Recorded seven Japan stop charges, including free elevated boardwalk access at Shiretoko when open. Pages show the JPY amount and its USD or PKR equivalent, then reconcile published costs with the original land estimate. The Japan conversion uses the 4 December Bank of Japan reference of JPY 160.94 per USD and the approved demo rate of PKR 276.4990 per USD. Maldives pages include the applicable accommodation Green Tax rates alongside the planning estimate. Accommodation and visitor charges stay TBD wherever there is no quote or published amount for the stop. [Bank of Japan FX table](https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261204.pdf#page=1) · [Maldives Inland Revenue Authority Green Tax](https://mira.gov.mv/Pages/View/whatisgreentax)
- Reviewed passenger service, seasonal access and entry references. Kamikochi's regular 2026 season has ended. Hanifaru access depends on the reserve's permit, operator and weather checks. Recheck visas and advisories for the intended dates and passport before the public presentation. [Kamikochi season notice](https://www.kamikochi.org/news/end-of-the-season26) · [Hanifaru protected area](https://protectedareas.environment.gov.mv/en/protected-areas/hanifaru-region) · [Maldives Immigration](https://www.immigration.gov.mv/visa/tourist-visa) · [Maldives weather alerts](https://v2.meteorology.gov.mv/alerts) · [Embassy of Japan in Pakistan](https://www.pk.emb-japan.go.jp/itpr_en/visiting_japan.html) · [Japan Safe Travel Information](https://www.japan.travel/en/japan-safe-travel-information/)
- Bundled one place-specific Wikimedia Commons photo per package, with source checksums verified before export. The twelve JPEGs total 1,466,278 bytes. Each is under 200 KB and at most 960 px on its longest side. Catalog cards and package pages use the local files. Package pages and `/credits` record attribution, licenses, resizing and display crops. JP2 credits Zairon for the Fushimi Inari entrance photo under CC BY-SA 4.0. [Original photo](https://commons.wikimedia.org/wiki/File:Kyoto_Fushimi_Inari-taisha_Eingangs-Torii.jpg) · [License](https://creativecommons.org/licenses/by-sa/4.0/)
- Passed the local catalog checker and WSGI tests for all 60 package pages and 322 map points. Checked the 65 Phase 3 stops for order, day coverage, source links and cost status. Verified the seven JPY charges, converted totals, currency redirect, and earlier SAR costs. All twelve JPEGs decoded and were served locally as `image/jpeg`, with credits on the package and credits pages.
- For the demonstration, open `/packages/MV3#stop-MV3-4` for the Hanifaru permit reference, `/packages/JP2#stop-JP2-2` for the JPY 800 Great Buddha Hall admission and `/packages/JP4#stop-JP4-3` for Kamikochi's seasonal access. The two published JP2 admissions total $8.08 at the demo reference rate. [Tōdai-ji admission](https://www.todaiji.or.jp/en/information/haikan/) · [Kinkaku-ji admission](https://www.shokoku-ji.jp/en/kinkakuji/access/)

### Open evidence by package

| Package | Evidence still needed |
|---|---|
| MV1 | Dated public boats and fares, same-day Guraidhoo return, National Museum entry and mosque visitor access. |
| MV2 | Maafushi–Dhigurah connection and quote, certified marine operator, site and equipment charges, weather and the operator's required interval before flying. |
| MV3 | Exact North Malé resort, Baa transfers and meal-plan rates, Hanifaru permit and guide, access window and price. |
| MV4 | Dated Hanimaadhoo flights and island boat, Utheemu palace admission, heritage access and the onward Gan connection. |
| MV5 | Dated Gan, Feydhoo and Fuvahmulah service, Dhigurah connections, operator quotes, weather buffer and optional marine activity fees. |
| MV6 | Dated hub transfers, Thulusdhoo boat fares, guesthouse quotes, and optional surf, equipment and resort charges. |
| JP1 | Dated Haneda terminal and ground connection, city fares, market hours and menus, and optional activity tickets. |
| JP2 | Dated Itami flights and transfer, applicable age or museum tickets, and optional Arashiyama garden or rail prices. |
| JP3 | Hakone pass coverage, live ropeway and boat operation, dated intercity tickets and the Haneda return. |
| JP4 | Dated Matsumoto service, Kamikochi reopening and trail status, reserved coach seats and fares. |
| JP5 | Dated Okadama service, eastern Hokkaido connections, Shiretoko road and boardwalk opening, and the fee for an optional guided ground trail. |
| JP6 | Hiroshima Museum entry slot, Beppu–Tokyo and Tokyo–Shin-Osaka reservations, and the dated Itami connection. |

**Start Phase 4 — Iran and Turkey content.**

## Phase 2 · Pakistan and Saudi Arabia content · 7 December 2026

**Status.** Complete in the working project. Date-specific evidence gaps are listed below.

- Added `data/pakistan_itineraries.py` and `data/saudi_itineraries.py`. Each plan follows the supplied airport loop in order and accounts for its catalog duration, ground legs, overnight stays and buffer days. Every route point includes a source and a specific follow-up where a time, charge, transfer or access rule is unresolved. Map pins are representative planning points.
- Added published prices for Lahore Fort, Hegra and Dadan. The pages show the local charge, convert it to USD or PKR, and show how the published amount fits into the original per-person land estimate. Other stop charges and transfer quotes stay TBD when primary sources did not establish them. Confirm current passenger service, travel conditions, access rules and permits for the selected dates before presentation. [Lahore Fort ticket information](https://lahorefortwcla.com/) · [Hegra Day Tour](https://www.experiencealula.com/en/things-to-do/experiences/hegra-day-tour) · [Dadan and Jabal Ikmah](https://www.experiencealula.com/en/things-to-do/experiences/dadan-and-jabal-ikmah-tour)
- Bundled one place-specific Wikimedia Commons photo per package in `public/assets/photos/`. The twelve files were downloaded and exported on 7 December 2026, with source checksums verified before compression. Each JPEG is at most 960 px on its longest side and under 200 KB. The combined size is 1,677,981 bytes. `data/package_photos.py` and the local `/credits` page record the authors, source links, licenses, alt text, and display cropping.
- Passed the catalog checker and local request tests for all 60 package pages, 12 reviewed itineraries, 69 linked route points, three priced stops, and USD/PKR conversion and redirect. The browser rendered the AlUla itinerary and land-cost notes. After bundling, verified all twelve JPEGs decode and are served locally as `image/jpeg`. Checked the image URL on each catalog card and package page and the associated source and license credit.
- For the team demonstration, open `/packages/PK2#stop-PK2-4` for Lahore Fort. Then open `/packages/SA3#stop-SA3-3` for Hegra, compare its SAR amount in USD and PKR, and look at the land-cost notes to see the balance that still needs quotes.

### Open evidence by package

| Package | Evidence still needed |
|---|---|
| PK1 · Hunza Valley Classic | Dated Gilgit service, safe Chilas access, Baltit Fort admission, road costs and optional boat fare. |
| PK2 · Lahore Food & Heritage Weekend | Dated airport transfer, mosque visitor access, menus, optional guided visits and the correct category for each timed admission. |
| PK3 · Skardu & Deosai Adventure | Dated Skardu service, Lower Kachura resort day access, Deosai road and entry status, 4×4 hire and Shigar Fort admission. |
| PK4 · Swat, Kalam & Chitral Cultural Loop | Road and security advisories, Lowari corridor conditions, Bumburet community and museum access, coach or vehicle quote, and return timing. |
| PK5 · Grand Heritage Tour | Taxila and Mohenjo-daro admission, Multan shrine visitor rules, exact long-distance ground service and the Islamabad return quote. |
| PK6 · K2 Base Camp Trek | Licensed operator's camp and turnaround plan, dated gateway access, trek permits and fees, porter and guide quote, insurance and emergency arrangements. |
| SA1 · Makkah & Madinah Spiritual Journey | Applicable visas, pilgrimage permits and access, Madinah reservations, dated rail fares, hotels and the return to Jeddah. |
| SA2 · Jeddah Old Town & Red Sea Food Trail | Heritage-house hours and charges, waterfront access, meal prices and airport transfers. |
| SA3 · AlUla Desert Heritage | Final Hegra and Dadan checkout price for the visitor category, Elephant Rock venue access, hotel and transfers. |
| SA4 · Riyadh, Diriyah & Edge of the World | At-Turaif passes, National Museum admission, escarpment access and vehicle quote. |
| SA5 · Asir Highlands & Farasan Islands | Dated Abha service, Rijal Almaa admission, both ferry crossings and fares, island transport and return-road timings. |
| SA6 · Kingdom Grand Circuit | Dated Madinah flights, AlUla–Riyadh transfer, Riyadh–Hofuf rail quote, chosen oasis component and overland return. |

Open a new session with **Start Phase 3 — Maldives and Japan content.**

## Phase 1 · Foundation and data model · 7 December 2026

**Status.** Complete in the working project.

- The team approved 276.4990 PKR per USD for the class demo, using the existing SBP reference rate. `settings.py` holds the single conversion setting.
- The plain Python entry point, shared layout, package and blog renderers, and seeded lists are in place. `data/routes.py` identifies checkpoints by package ID and one-based position in that package's route. Sample flight departure records carry the origin airport's time zone and sort chronologically across time zones.
- All 60 catalog records and all six blog briefs, ten reviews, and eight comments match the supplied Markdown. The catalog checker passed the ten country counts, tier counts, checkpoint references and coordinates, discussion links, and departure order for ten sample flights per country.
- From a fresh Python process, verified all 60 package pages and 322 route points, all six blog pages and their seeded comments, ten seeded reviews, flight selection for each destination, and the currency redirect and cookie.
- To demonstrate, open `/packages/PK1#stop-PK1-4` on the local site. The Pakistan catalog's PK1 record gives Hunza Valley Classic, Attabad Lake at stop 4, and the linked review by Faizan Ahmed. The currency switch displays the same estimated land cost as $600 or PKR 165,899.
- Stop costs, duration evidence, photos, and airport service checks are content work for the following phases. Flight dates remain illustrative. The Phase 1 checks ran locally.

Open a new session with **Start Phase 2 — Pakistan and Saudi Arabia content.**

## Initial class demo · 7 December 2026

- Created a working Python web demo in a separate Safarnama project folder. Imported 60 Appendix A packages, six blog briefs, ten reviews, and eight comments.
- Implemented the country catalog, group filters, two-per-tier budget calculation, USD and PKR display, illustrative flight dates, package routes, Likes, sharing, blog and discussion forms, responsive navigation, FAQ, About and photo credits.
- Local WSGI checks covered all 60 package routes, the six article routes, 10 flight lists, currency redirects, page assets, reviews and blog comments.
- Published the source on [GitHub](https://github.com/Synthetica-pj/Safarnama) and deployed the [class demo on Vercel](https://safarnama-fawn-iota.vercel.app/) in the synthetica-pj workspace. Verified the live homepage, images, map tiles and USD/PKR switch. The first release was deployed directly from the project source.
- The initial review identified gaps in per-stop duration and pricing, travel and visa checks, flight schedule verification, the image coverage of individual stops, and team biographies. The inquiry form needs the owner's Formspree ID and a delivery test.
