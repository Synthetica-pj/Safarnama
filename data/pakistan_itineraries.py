"""Pakistan route notes for the six supplied Appendix A packages."""

from data.itinerary_records import checkpoint_plan, evidence, price


PAKISTAN_AIRPORTS = "https://paa.gov.pk/"
NORTHERN_MAP = "https://tourism.gov.pk/publications/northern_pak_guidemap.pdf"
HUNZA_GUIDE = "https://tourism.gov.pk/publications/DISTRICT%20HUNZA.pdf"
K2_GUIDE = "https://askoleexpeditions.com/expeditions/k2-base-camp-concordia-trek/"
TREKKING_RULES = "https://www.dtsgb.gog.pk/regulations"

PAKISTAN_EVIDENCE = {
    "GIL": evidence("Pakistan Airports Authority", PAKISTAN_AIRPORTS,
                    "Confirm ground pickup at Gilgit and keep a road contingency if weather disrupts the approach.", NORTHERN_MAP),
    "LHE": evidence("Pakistan Airports Authority", PAKISTAN_AIRPORTS,
                    "Confirm the terminal pickup and price the transfer to central Lahore."),
    "KDU": evidence("Pakistan Airports Authority", PAKISTAN_AIRPORTS,
                    "Confirm arrival pickup and quote accommodation for a weather delay."),
    "PEW": evidence("Pakistan Airports Authority", PAKISTAN_AIRPORTS,
                    "Arrange ground transport to and from the Peshawar terminal."),
    "ISB": evidence("Pakistan Airports Authority", PAKISTAN_AIRPORTS,
                    "Confirm the terminal and quote the ground transfer for the gateway."),
    "Chilas": evidence("Department of Archaeology and Museums, Chilas rock carvings", "https://doam.gov.pk/public/sites/8282",
                      "Confirm a safe public approach to the carving site and obtain the room, vehicle and any local access quote.", NORTHERN_MAP),
    "Karimabad": evidence("Gilgit-Baltistan Tourism Department, Baltit Fort",
                          "https://e-tourism.visitgilgitbaltistan.gov.pk/tourist-destinations/baltit-fort",
                          "Obtain the Baltit Fort entry price for the visitor category and a separate room rate.", HUNZA_GUIDE),
    "Attabad Lake": evidence("Pakistan Tourism Development Corporation, Hunza district guide", HUNZA_GUIDE,
                             "Confirm lakeside access and obtain a boat quote only if the traveler chooses to take one."),
    "Passu": evidence("Gilgit-Baltistan Tourism Department, Passu Cones",
                      "https://e-tourism.visitgilgitbaltistan.gov.pk/tourist-destinations/passu-cones-hunza",
                      "Confirm the public viewpoint and quote onward road travel and any optional guided walk."),
    "Walled City": evidence("Punjab Walled Cities and Heritage Areas Authority, walking route",
                           "https://walledcitylahore.gop.pk/lahore-walled-city-walking-tour/",
                           "Check any paid interior visits and quote a guide only if requested."),
    "Badshahi Mosque": evidence("Punjab Auqaf and Religious Affairs Department",
                               "https://auqaf.punjab.gov.pk/badshahi-mosque",
                               "Confirm visitor access around prayer times and any applicable charges with the mosque."),
    "Lahore Fort": evidence("Lahore Fort visitor and ticket information", "https://lahorefortwcla.com/",
                           "Recheck the relevant ticket category and price any timed or special tour separately.",
                           fee=price(100, "PKR", "General-public daytime admission. The operator also lists PKR 1,000 for foreign visitors and PKR 30 for students.")),
    "Food Street": evidence("Punjab Walled Cities and Heritage Areas Authority, Fort Road Food Street",
                           "https://walledcitylahore.gop.pk/from-gawalmandi-to-the-fort-road/",
                           "Get current menu prices for the selected restaurants."),
    "Skardu": evidence("Gilgit-Baltistan Tourism Department, Skardu district", "https://www.visitgilgitbaltistan.gov.pk/public/index.php/district/id/3",
                       "Quote rooms, meals, town transfers and any optional entry tickets for the chosen dates."),
    "Shangrila Lake": evidence("Gilgit-Baltistan Tourism Department, Lower Kachura Lake",
                              "https://e-tourism.visitgilgitbaltistan.gov.pk/tourist-destinations/kachura-lake-shangrila-lake",
                              "Confirm resort day-visitor access, entry charges and any separate boating fare.",
                              "https://shangrilaresorts.com.pk/contact/"),
    "Deosai Plains": evidence("Gilgit-Baltistan Tourism Department, Deosai",
                              "https://e-tourism.visitgilgitbaltistan.gov.pk/tourist-destinations/deosai",
                              "Confirm road opening, permitted route, visitor entry category and 4×4 quote with local operators."),
    "Shigar Fort": evidence("Gilgit-Baltistan Tourism Department, Shigar Fort",
                           "https://e-tourism.visitgilgitbaltistan.gov.pk/tourist-destinations/shigar-fort",
                           "Confirm fort or museum tour access, admission and any room upgrade quote."),
    "Swat": evidence("Pakistan Tourism Development Corporation, northern Pakistan route guide", NORTHERN_MAP,
                    "The map pin represents Mingora. Confirm ticketed stops, local access and room rates."),
    "Kalam": evidence("Pakistan Tourism Development Corporation, northern Pakistan route guide", NORTHERN_MAP,
                     "Confirm road conditions upstream of Bahrain, park or local access charges, and the appropriate vehicle."),
    "Chitral": evidence("Pakistan Tourism Development Corporation, northern Pakistan route guide", NORTHERN_MAP,
                       "Confirm Lowari corridor conditions, town access and the room and vehicle quote."),
    "Kalash Valleys": evidence("Tourism Corporation Khyber Pakhtunkhwa, Kalash guide",
                              "https://tourism.gov.pk/publications/Kalash%20Broucher%2023x18.pdf",
                              "Bumburet represents this route point. Confirm community access, photography consent and museum admission."),
    "Taxila": evidence("Punjab Archaeology, Taxila Museum", "https://taxilamuseum.punjab.gov.pk/",
                       "Confirm separate museum or archaeological-site tickets and current visitor categories.",
                       "https://whc.unesco.org/en/list/139/"),
    "Lahore": evidence("UNESCO, Lahore Fort and Shalamar Gardens", "https://whc.unesco.org/en/list/171/",
                       "Confirm each heritage admission, included meals and intercity transport for this package."),
    "Multan": evidence("Department of Archaeology and Museums, Tomb of Shah Rukn-i-Alam",
                       "https://doam.gov.pk/public/sites/6431",
                       "Confirm shrine visitor access, photography rules and the local guide or transfer quote."),
    "Mohenjo-daro": evidence("Sindh Directorate General of Antiquities, Mohenjo-daro",
                             "https://antiquities.sindhculture.gov.pk/tour/mohenjodaro-larakana/",
                             "Confirm site and museum admission, local transfer price and any heat or closure changes.",
                             "https://whc.unesco.org/en/list/138/"),
    "Askole": evidence("Askole Expeditions, guided K2 itinerary", K2_GUIDE,
                       "Confirm the start trailhead, jeep quote, permits and applicable porter arrangements.", TREKKING_RULES),
    "Concordia": evidence("Askole Expeditions, guided K2 itinerary", K2_GUIDE,
                          "Obtain a written operator quote covering camps, meals, guiding, porter loads and any permit or environmental fee.",
                          TREKKING_RULES),
    "K2 Base Camp": evidence("Gilgit-Baltistan Directorate of Tourist Services, trekking requirements",
                             TREKKING_RULES, "Confirm permit costs, emergency arrangements, insurance and the operator's turnaround policy.",
                             K2_GUIDE),
}

PAKISTAN_ITINERARIES = {
    "PK1": {
        "summary": "Follow the Karakoram Highway south to Chilas, then turn north for two nights in Karimabad, a lakeside stop at Attabad and the Passu Cones. Spend the final night in Gilgit for an easier airport transfer.",
        "budget": "Plan for six nights, breakfasts and road meals, the guide and vehicle, and standard fort admission. The road transfer covers the Chilas detour in both directions. Set aside extra for boating at Attabad, room upgrades and any extra night caused by disruption.",
        "stops": [
            checkpoint_plan(
                "GIL", 1, 1, "Arrival and an easy first afternoon",
                "Meet your guide at Gilgit Airport and check in at your hotel. Use the afternoon for a meal, cash and supplies, and a briefing about the Karakoram Highway. If you arrive in daylight, take a short walk near the hotel.",
                "Leave for Chilas on day 2 by private vehicle on the Karakoram Highway. Keep most of the day open for the drive, with a meal stop along the way. Your driver should choose safe places to pull over.",
                confirmation="Get the pickup time and driver’s number, confirm space for everyone’s bags, and check the latest highway conditions with your operator before leaving Gilgit.",
            ),
            checkpoint_plan(
                "Chilas", 2, 2, "Up to 1–2 hours around town or at an accessible site",
                "Drive south on the Karakoram Highway with a meal stop and daylight breaks where your driver can safely pull over. Spend the night in Chilas. If your guide can arrange access, see the Indus rock carvings. An early check-in is an easy alternative.",
                "Retrace the highway north past the Gilgit area on day 3, then continue into Hunza toward Karimabad. Treat this as a drive day. Save the bazaar for after hotel check-in if there is daylight.",
                confirmation="Agree on the departure time, a meal stop and the hotel drop-off in Karimabad. Ask whether the vehicle can reach the hotel entrance or whether the last stretch is on foot.",
            ),
            checkpoint_plan(
                "Karimabad", 3, 4, "2–3 hours for Baltit Fort and the nearby lanes",
                "Day 3. Follow the highway north through Gilgit into Hunza. Check in at Karimabad, then stretch your legs in the bazaar and choose somewhere nearby for dinner.\n"
                "Day 4. Tour Baltit Fort in the morning and look out over the terraced villages. After lunch, take a slower walk in the lanes below the fort. Spend a second night in Karimabad.",
                "Check out in Karimabad on day 5 and follow the Karakoram Highway north to Attabad Lake. Leave the bags with your driver and start at an established shore viewpoint. Build in a lunch stop so anyone skipping the optional boat has an easy place to wait.",
                confirmation="Check the fort’s opening hours and ticket category. Agree on the lake drop-off and pickup points and make sure your luggage can stay securely with the driver on this hotel-change day.",
            ),
            checkpoint_plan(
                "Attabad Lake", 5, 5, "1–2 hours on shore, longer if you book a boat",
                "Spend the morning at an established shore viewpoint. Take an optional boat outing if conditions suit your group, or spend the time by the water. After lunch, continue north to your guesthouse near Gulmit or Passu.",
                "Continue north along the highway to your guesthouse near Gulmit or Passu on day 5. Check in before dinner, then leave for a public Passu Cones viewpoint on day 6. This keeps the lake visit and the longer drive back to Gilgit on separate days.",
                confirmation="If you book a boat, agree on the total fare, return point and safety equipment. Ask the guesthouse when dinner is available and have your driver confirm the morning pickup and the viewpoint where your group will get out.",
            ),
            checkpoint_plan(
                "Passu", 6, 6, "1–2 hours for a viewpoint and a short local walk",
                "See the Passu Cones from an established viewpoint and choose a short village walk if it suits the group. Keep time for lunch before the afternoon drive south to your Gilgit hotel.",
                "Drive south on day 6 through the Attabad and Hunza corridor and sleep in Gilgit. Keep the short hotel-to-airport transfer for day 7 so the longest drive is behind you.",
                confirmation="Check the road with your driver before setting out, agree on where to stop for lunch, and reconfirm tomorrow’s terminal pickup when you reach the Gilgit hotel.",
            ),
            checkpoint_plan(
                "GIL", 7, 7, "Departure transfer and airline check-in",
                "Have breakfast and check out with your bags ready for the airport pickup. Allow time for the terminal ride and check-in. Keep a road alternative with your operator if the regional service is disrupted.",
                confirmation="Confirm your departure status and check-in window directly with the carrier. Ask the operator what an extra night or a later road departure would cost if your connection changes.",
            ),
        ],
    },
    "PK2": {
        "summary": "Stay in one Lahore hotel for four days. Start at Delhi Gate and the Wazir Khan area, then spend separate blocks at Badshahi Mosque, Lahore Fort and Fort Road Food Street.",
        "budget": "The land estimate is for three hotel nights, airport rides, local transport, meals and standard fort admission. Allow extra for a private guide, special tours and restaurant upgrades. At Lahore Fort, use the posted price for your visitor category.",
        "stops": [
            checkpoint_plan(
                "LHE", 1, 1, "Arrival, hotel transfer and bag drop",
                "After landing, drop your bags at your Lahore hotel and save its address for the return trip. If traffic or arrival runs late, shorten the old-city walk and keep lunch flexible.",
                "Take a car or taxi to Delhi Gate when you are ready to walk. Finish the outing at a gate or main street where the ride back to your hotel is easy to arrange.",
                confirmation="Ask the hotel about early bag drop, agree on the terminal pickup point and fare, and allow enough daylight for the lanes around Delhi Gate.",
            ),
            checkpoint_plan(
                "Walled City", 1, 1, "2–3 hours for the old-city walk and a tea stop",
                "Start on foot at Delhi Gate and walk toward the Wazir Khan area. Leave time for street façades, shops and market lanes, then stop for lunch or tea. Optional interior visits can fit around your arrival time.",
                "Finish the Delhi Gate walk at a main street and return to your hotel on day 1. On day 2, take a ride to the Badshahi Mosque precinct, or walk from your lodging if you are staying nearby. Set aside time to enter the courtyard and choose a nearby lunch stop before heading back.",
                confirmation="Check visitor access around prayers and ask about clothing, shoes and bag rules. Choose a named gate or landmark for the ride back. If your group needs a shorter walk, arrange the closest available drop-off with your driver.",
            ),
            checkpoint_plan(
                "Badshahi Mosque", 2, 2, "45–90 minutes outside prayer closures",
                "Spend the morning at Badshahi Mosque, with time for the red sandstone entrance and the broad courtyard. Follow the attendants’ guidance, dress respectfully and plan lunch and the rest of your day around prayer and visitor hours.",
                "Return to the same old-city precinct on day 3 for Lahore Fort. The mosque and fort are close enough to combine on foot if your schedule changes, but the planned route gives each its own visit.",
                confirmation="Check which fort gate is open, the applicable ticket price and visitor hours. Ask about steps and walking surfaces if anyone in your group needs an easier entry route.",
            ),
            checkpoint_plan(
                "Lahore Fort", 3, 3, "2–3 hours for the public grounds and courtyards",
                "Start in the cooler part of the day to explore Lahore Fort’s public courtyards and the Picture Wall. Check which interiors need a separate ticket and choose one if you have time. Leave the evening for Fort Road.",
                "Walk from the Lahore Fort precinct toward Fort Road Food Street on day 3. If you visit the fort in the morning, take a break at your hotel or stop for tea before coming back for dinner. Keep the restaurant name and a nearby main-street landmark handy for your ride home.",
                confirmation="Check that your ticket covers the areas you want. Ask the restaurant about table availability, rooftop stairs and posted prices if you have a particular view or budget in mind.",
            ),
            checkpoint_plan(
                "Food Street", 3, 3, "1–2 hours for dinner",
                "Choose a sit-down dinner on Fort Road after visiting the fort. Compare menus, take a short walk for evening views of the precinct, and agree on a main-street pickup point before sitting down.",
                "Return to your hotel after dinner. On day 4, check out and take a booked ride to Lahore Airport. Keep a Punjabi breakfast nearby as an option when timing allows.",
                confirmation="Confirm hotel checkout, the driver’s pickup time and which terminal to use. Allow a city-traffic buffer before check-in and keep breakfast close to the hotel.",
            ),
            checkpoint_plan(
                "LHE", 4, 4, "Airport transfer and airline check-in",
                "Try a Punjabi breakfast near your hotel if pickup timing allows. Check out, collect your bags and leave enough time for city traffic and airport check-in.",
                confirmation="Recheck the departure time and terminal shortly before you leave. Keep your booking and hotel pickup details handy in case the journey takes longer than planned.",
            ),
        ],
    },
    "PK3": {
        "summary": "Use Skardu as your base for Lower Kachura and a seasonal Deosai visit. Spend two days around Shigar and return to Skardu for the final night. Days 3, 5 and 7 offer room to adapt to weather and access.",
        "budget": "Plan for nine nights, meals, regular road transport, a Deosai 4×4, guide time and park and fort admissions. Ask whether the vehicle rate includes fuel and waiting time. Resort day entry, boating and room upgrades can add to your total.",
        "stops": [
            checkpoint_plan(
                "KDU", 1, 1, "Arrival and a light first afternoon",
                "Meet the operator after baggage claim and check in at your Skardu hotel. Have a meal, take a short walk nearby if there is daylight and confirm the first pickup with your host.",
                "Take the booked road transfer into Skardu and use that hotel as your base for the first outings. Set aside travel time even if your hotel looks close on the map.",
                confirmation="Share your arrival details and agree on a meeting point. Confirm whether the operator can move the hotel and road bookings if arrival changes.",
            ),
            checkpoint_plan(
                "Skardu", 2, 3, "2–3 hours for a light half-day outing",
                "Day 2. Take an easy town walk and check the layers, water storage and day gear you’ll need for Deosai. Keep the evening close to the hotel.\n"
                "Day 3. Visit a nearby viewpoint in clear weather or keep the day for arrival delays. Pick up snacks and water for the next road outings.",
                "Make Lower Kachura a day trip on day 4. Use Skardu as your return point and keep the ride and walk separate so the group can spend the time it wants by the water.",
                confirmation="Check resort day access at Lower Kachura, the visitor entrance and whether a shore visit and boat ride are priced separately. Agree on the driver’s waiting and return times.",
            ),
            checkpoint_plan(
                "Shangrila Lake", 4, 5, "1–2 hours at Lower Kachura, plus transfer time",
                "Day 4. Confirm the day-visitor gate and spend time on the open part of the Lower Kachura shore. Leave room for photos or a meal before your driver takes you back to Skardu.\n"
                "Day 5. Choose another accessible lake outing with your driver or rest at the hotel. Confirm the Deosai approach before committing to the next morning.",
                "Return to your Skardu hotel after the lake visit. Leave from Skardu in a suitable 4×4 on day 6 for Deosai, with day 7 held in reserve. Treat the park as a day trip and arrange the return to your Skardu-area lodging before setting off.",
                confirmation="Ask your driver which approach is open, where entry fees are collected and whether fuel, waiting and a packed lunch are included. Agree on a turnaround time and a lower-valley outing if both park days are unavailable.",
            ),
            checkpoint_plan(
                "Deosai Plains", 6, 7, "2–4 hours at open viewpoints, plus the road journey",
                "Day 6. Take a suitable vehicle and use the open Deosai approach with your guide. Choose short daylight stops near the vehicle, then return to your base at a lower elevation.\n"
                "Day 7. Use the reserve day if access delayed the plains visit. If both days are closed, choose a lower-valley outing with a dependable return and keep your Shigar plans.",
                "Return to your Skardu-area base after the plains. On day 8, drive into Shigar, drop your bags at your lodging if you are staying there, and spend the rest of the day at the fort and in the lanes nearby. Keep lunch close to the fort so the group can split up if it wants.",
                confirmation="Check the fort’s public tour arrangements before leaving Skardu. Confirm which areas your ticket covers, where the driver can wait and whether any members of your group need a shorter route from the drop-off.",
            ),
            checkpoint_plan(
                "Shigar Fort", 8, 9, "1–2 hours at the fort, with separate valley time",
                "Day 8. Drive from Skardu to Shigar. Visit the fort’s public or guided areas if open, with time for lunch nearby.\n"
                "Day 9. Take a slower Shigar Valley outing and allow time for photos. Return to your Skardu hotel for the last night and confirm the terminal pickup before settling in.",
                "Return from Shigar to Skardu on day 9. Arrange the day 10 airport ride from the hotel rather than trying to cover the whole route from Shigar before check-in.",
                confirmation="Confirm the fort tour timetable and any meal or entry fees. Verify the last-night hotel booking, group luggage space and the next morning’s airport pickup.",
            ),
            checkpoint_plan(
                "KDU", 10, 10, "Terminal transfer and airline check-in",
                "Have breakfast and check out with your bags ready for the booked ride. Allow a buffer at the terminal. The Skardu base gives you a place to wait or revise arrangements if departure shifts.",
                confirmation="Check your departure status and the hotel’s extra-night terms. Ask the operator what road alternatives are practical for your dates if regional services change.",
            ),
        ],
    },
    "PK4": {
        "summary": "Travel from Peshawar into lower Swat, then upstream to Kalam and across to Chitral and Bumburet. The longer road legs have their own days, with an overnight stop on the return toward Peshawar.",
        "budget": "Allow for twelve nights, meals, fuel and the long vehicle legs. Add any specialist vehicle needed for Kalam or Bumburet, local guide time, museum visits and festival-season room premiums. Ask whether the overnight return stop is included.",
        "stops": [
            checkpoint_plan(
                "PEW", 1, 1, "Arrival and an overnight near Peshawar",
                "Meet your driver after arriving in Peshawar and stay nearby for the first night. If arrival allows, take a short walk near your hotel. At dinner, review the Swat lodging, road stages and vehicle arrangements for the valleys.",
                "Start day 2 toward Mingora or Saidu Sharif. Plan arrival at the hotel before the evening and save the first dedicated heritage visit for the next day.",
                confirmation="Check current access and advisories for your route with the local operator. Confirm the first hotel and vehicle pickup, and agree on how the driver will handle any diversion.",
            ),
            checkpoint_plan(
                "Swat", 2, 4, "2–3 hours for each local outing",
                "Day 2. Transfer to Mingora or Saidu Sharif. Check in, find a nearby meal and agree where the driver will meet you tomorrow.\n"
                "Day 3. Plan a public heritage visit around Saidu Sharif. Give it enough time for the ride, access and a relaxed visit.\n"
                "Day 4. Take a second short outing in lower Swat in clear weather, or use the day for delays. Confirm road access to Kalam before packing.",
                "Follow the valley road upstream through Bahrain on day 5 to your Kalam lodging. Plan a simple check-in day and give the driver time to manage slower road sections.",
                confirmation="Check the road upstream of Bahrain and the type of vehicle needed. Ask the Kalam hotel about its drop-off point and whether it can hold the room if the transfer takes longer.",
            ),
            checkpoint_plan(
                "Kalam", 5, 7, "2–3 hours for a local walk if conditions suit",
                "Day 5. Travel upstream via Bahrain to Kalam. Check where the driver can reach your lodging and leave the evening free.\n"
                "Day 6. Take a village or riverside walk if your guide confirms access and conditions. Stop for tea or lunch before heading back.\n"
                "Day 7. Descend from Kalam and stay at the agreed staging stop to break up the longer drive to Chitral.",
                "Continue on day 8 from your staging hotel via Dir and the Lowari corridor. Keep daylight for the road and a meal break on the way to your Chitral hotel.",
                confirmation="Get the staging hotel address, departure time and vehicle details in advance. Have the operator check the Lowari road and tunnel before departure and agree on when to call your Chitral hotel if a diversion changes arrival.",
            ),
            checkpoint_plan(
                "Chitral", 8, 10, "2–3 hours for a town outing",
                "Day 8. Drive via Dir and the Lowari corridor. Keep stops short enough to reach your accommodation in daylight.\n"
                "Day 9. Spend an easy day on foot in Chitral town. Choose a market or public viewpoint, with a rest break at your lodging.\n"
                "Day 10. Leave time for a meal in town while your driver checks the Bumburet road, vehicle access and community visit.",
                "On day 11, leave Chitral with an operator-approved local vehicle for Bumburet. Meet your host at an agreed location and drop off overnight bags before visiting the museum or choosing a short public village walk. Leave the following morning open for the start of the return drive.",
                confirmation="Ask about current registration or access requirements for your group, the appropriate vehicle, where to stay, and which parts of the village welcome visitors. Agree on photography etiquette with your host.",
            ),
            checkpoint_plan(
                "Kalash Valleys", 11, 12, "2–4 hours for a museum and community-led outing",
                "Day 11. Meet your host in Bumburet and give the cultural museum time if it is open. Walk through places open to visitors, listen to the local context and ask before photographing people.\n"
                "Day 12. Have breakfast or take a short agreed walk before beginning the return. Break the long road journey at the overnight stop arranged with your operator.",
                "Leave on day 12 for the agreed overnight break on the route back via the Lowari corridor. Finish the journey toward Peshawar on day 13. The overnight break is part of the route, so include it when booking the vehicle.",
                confirmation="Confirm the return vehicle, overnight stop and latest sensible departure. Build a generous buffer before any separate connection from Peshawar and agree with your operator how to handle a road delay.",
            ),
            checkpoint_plan(
                "PEW", 13, 13, "Final road leg and terminal transfer",
                "Continue from the overnight stop toward the Peshawar terminal. Keep the last day for the drive and departure, with enough time to absorb a road delay.",
                confirmation="Recheck the expected arrival at the terminal and applicable check-in window with your driver and carrier. If the timing is tight, arrange a later departure or an extra night before travel.",
            ),
        ],
    },
    "PK5": {
        "summary": "Spend sixteen days on the heritage route from Islamabad and Taxila through Lahore and Multan to Mohenjo-daro. The last three days take you back to Islamabad, including an overnight near the departure gateway.",
        "budget": "Plan for fifteen nights, intercity travel, hotel transfers, meals and museum and heritage admissions. Compare a through-car quote with separate rail and taxi bookings. Ask which heritage visits or local guides are included and what you would pay separately.",
        "stops": [
            checkpoint_plan(
                "ISB", 1, 1, "Arrival and a night near the Islamabad–Taxila corridor",
                "Meet your pickup, check in near the Islamabad–Taxila corridor and keep the afternoon close to your hotel. Confirm where to leave the bags for Taxila and where your later intercity transfer starts.",
                "Set out by road to Taxila on day 2. Start at the museum, then use the same vehicle or an arranged pickup for the archaeological site that fits the day.",
                confirmation="Check the hotel pickup and whether bags stay at the hotel or travel with you. Confirm museum and site opening hours separately before paying for transport.",
            ),
            checkpoint_plan(
                "Taxila", 2, 3, "2–4 hours for the museum and one nearby site",
                "Day 2. Start at Taxila Museum, then visit one nearby archaeological site, such as Sirkap. Choose a stop that fits your walking time and check how the separate admissions work.\n"
                "Day 3. Visit a second site, such as Jaulian if access suits you, or use the day to rest. Keep the evening clear to pack for the longer drive.",
                "Use day 4 for the intercity drive to Lahore. Keep the evening for hotel check-in and a nearby meal, then give the fort and mosque a fresh morning.",
                confirmation="Ask how separate museum and site tickets work. Before the drive, confirm the luggage handover, who handles tolls, the agreed rest stops and the Lahore hotel drop-off.",
            ),
            checkpoint_plan(
                "Lahore", 4, 7, "2–4 hours per heritage outing",
                "Day 4. Travel to Lahore, check in and have dinner near the hotel. Save the more involved visits for the next morning.\n"
                "Day 5. Pair the Lahore Fort courtyards with the Badshahi Mosque precinct. Allow time to enter each site, visit its principal public areas and stop for lunch.\n"
                "Day 6. Explore the Walled City gates and lanes in daylight and sit down for a Punjabi meal. Choose a known gate for pickup.\n"
                "Day 7. Revisit a favorite or use the day to cover a changed opening. Confirm baggage and the arrival plan for Multan.",
                "Travel to Multan on day 8 by prebooked road transfer or a rail service available for your dates. Plan the hotel drop-off before adding any sightseeing that evening.",
                confirmation="If taking rail, confirm the departure and arrival stations, ticket and baggage arrangements, and rides at both ends. For a car, confirm tolls, rest stops and the drop-off address.",
            ),
            checkpoint_plan(
                "Multan", 8, 10, "2–3 hours for the shrine precinct",
                "Day 8. Travel south to Multan. Keep dinner near your hotel and check the approach to the shrine precinct for tomorrow.\n"
                "Day 9. Visit the Shah Rukn-i-Alam precinct and allow time to understand the shrine setting. Follow local guidance around entry and photographs.\n"
                "Day 10. Walk a short bazaar circuit, stop for lunch and buy supplies for the drive into Sindh.",
                "Leave Multan on day 11 for your Larkana-area hotel. Give the road leg a full day, including the meal break and any change of driver. Unpack and rest that evening so you can leave early for Mohenjo-daro on day 12 and visit the exposed grounds before the hotter part of the day.",
                confirmation="Agree on the route, driver and refuel or meal stops before leaving Multan. Have your hotel confirm late check-in and ask your driver about the gate and opening time at Mohenjo-daro, the pickup point, and whether the museum can be visited on the same outing.",
            ),
            checkpoint_plan(
                "Mohenjo-daro", 11, 13, "2–3 hours for the ruins and museum",
                "Day 11. Reach your Larkana-area hotel and get water for the next morning. Set a driver meeting point before you visit the site.\n"
                "Day 12. Go early to Mohenjo-daro. Give the archaeological remains and site museum separate time if both are open. Carry water and use shaded stops.\n"
                "Day 13. Keep a reserve morning for anything weather or access delayed, then prepare for the long return north.",
                "Day 14. Take the first booked road or rail leg toward Islamabad, with time between your connection and check-in at the overnight stop.\n"
                "Day 15. Finish the transfer north. Stay in the Islamabad area near a dependable airport pickup and keep the evening quiet for packing.",
                confirmation="Ask about ruins and museum tickets separately and confirm where the driver will wait. Check every return booking, overnight location and last-night hotel before leaving Larkana.",
            ),
            checkpoint_plan(
                "ISB", 16, 16, "Hotel checkout, airport transfer and check-in",
                "After the two-day return, check out of your Islamabad-area hotel. Leave room for traffic, baggage and check-in, and keep your pickup details and travel booking handy.",
                confirmation="Confirm pickup, terminal and departure check-in details once you reach the last hotel. Give the driver the hotel’s exact pickup point and keep your transport booking handy.",
            ),
        ],
    },
    "PK6": {
        "summary": "This 21-day guided expedition starts in Skardu, approaches the Baltoro route from Askole and stages at Concordia. The optional K2 Base Camp outing depends on the expedition leader’s decision, followed by a staged return and a Skardu buffer.",
        "budget": "Compare expedition prices using the same route and number of nights. Your main costs are Skardu lodging, off-road transport, guides and porters, trek meals, camp gear and applicable fees. Ask your operator what insurance and evacuation cover you need, which gear you supply yourself and what extra nights cost if the return is delayed.",
        "stops": [
            checkpoint_plan(
                "KDU", 1, 1, "Arrival and hotel transfer",
                "Meet the expedition team at Skardu Airport and check in at the operator’s hotel. Keep documents and essential kit accessible for the briefing and gear check.",
                "Travel by road to the operator’s Skardu hotel. Days 2 and 3 are set aside for preparation and for delayed people or luggage.",
                confirmation="Confirm the team’s pickup contact and hotel address. Ask how your operator handles disrupted arrivals before the group sets out for the roadhead.",
            ),
            checkpoint_plan(
                "Skardu", 2, 3, "Two preparation days",
                "Day 2. Review the camp plan, documents, permits, emergency arrangements and equipment with the operator. Find out what the crew supplies and what belongs in your day bag.\n"
                "Day 3. Keep a reserve day for late arrivals, gear adjustments and the porter handover. Confirm when shared bags will be collected before buying any replacements.",
                "On day 4 take the operator’s off-road vehicle to the accessible Askole roadhead. Transfer baggage to the crew and stay at the camp your operator has confirmed.",
                confirmation="Ask the operator to verify permit and insurance requirements, camp sequence, road status and expedition emergency arrangements. Get the group’s departure and bag handover instructions before packing.",
            ),
            checkpoint_plan(
                "Askole", 4, 10, "Operator-led stages with a flexible rest day",
                "Day 4. Ride the approved road approach to the accessible Askole roadhead. Agree on the luggage handover and first camp before the vehicle leaves.\n"
                "Day 5. Begin the staged approach at the guide’s pace. Confirm the camp and get used to the routine for water, bags and meals.\n"
                "Day 6. Follow the leader’s camp plan. Keep warm layers within reach and report how you feel at the evening check-in.\n"
                "Day 7. Continue toward the Paiju staging area if the plan allows. Adjust your kit at camp and check the next departure.\n"
                "Day 8. Keep the scheduled rest or acclimatization block flexible. Attend the guide’s briefing about weather, trail conditions and the next camp.\n"
                "Day 9. Continue along the chosen Baltoro approach with the group. Allow more time for agreed breaks if the surface slows the pace.\n"
                "Day 10. Follow the confirmed camp sequence toward the Urdukas area or the operator’s alternative. Discuss tomorrow’s stage with the leader at camp.",
                "After the day 10 camp, head toward the Concordia area on day 11 if the expedition leader clears the next stage. Keep your day kit separate from the porter load and leave the arrival evening free for the camp briefing.",
                confirmation="At the briefing, confirm the next camp, walking block, water and meal stops, and when the crew will deliver your baggage. Ask how the leader will shorten or delay the stage if conditions or anyone’s pace change.",
            ),
            checkpoint_plan(
                "Concordia", 11, 12, "Two days for camp, rest and the leader’s route decision",
                "Day 11. Reach the Concordia-area camp if conditions permit. Settle at the spot designated by the guide and take photos from areas cleared by the team.\n"
                "Day 12. Rest or take a short approved outing. Keep the next day flexible while the leader discusses the base-camp visit with the group.",
                "The expedition leader will either approve the out-and-back toward K2 Base Camp on day 13 or begin the agreed return plan. Stay with the group and follow the leader’s choice of route and turnaround.",
                confirmation="Ask the leader about the day’s group readiness, trail and weather assessment, turnaround point and how the team will stay in contact if plans change.",
            ),
            checkpoint_plan(
                "K2 Base Camp", 13, 18, "Optional guided outing, followed by staged return days",
                "Day 13. Take the optional guided outing toward K2 Base Camp only if the expedition leader clears it. Agree on where to turn around and leave time to return to camp.\n"
                "Day 14. Start retracing the Baltoro route using the operator’s camp plan. Keep the stage manageable after the longer outing.\n"
                "Day 15. Continue to a lower camp. Check boots and socks during breaks and flag equipment issues before the next morning.\n"
                "Day 16. Stay with the group on the next descent stage. Pack your personal items so the baggage crew can move on time.\n"
                "Day 17. Follow the permitted return camps. Use the evening briefing to agree on any changes to the final walking or vehicle leg.\n"
                "Day 18. Finish the planned approach toward the pickup roadhead. Keep the driver’s schedule flexible if the last walk takes longer.",
                "Day 19. Meet the vehicle at the pickup roadhead your operator confirms. Continue to Skardu and check in after the vehicle leg.\n"
                "Day 20. Use the Skardu buffer to rest, sort returned equipment and confirm the next connection. Leave the rest of the day clear if the trek runs late.",
                confirmation="Confirm the pickup roadhead, how gear will move from porters to the vehicle, and what extra camp or hotel arrangements are available. Agree who will contact the driver and Skardu hotel if your return date changes.",
            ),
            checkpoint_plan(
                "KDU", 21, 21, "Hotel checkout, airport transfer and baggage check",
                "After the return drive and buffer day in Skardu, check out and take the confirmed airport transfer. Sort your returned kit before packing and keep documents and anything you need to declare within reach.",
                confirmation="Check departure status, baggage handling and the driver’s pickup time. Ask the operator what changeable lodging and onward transport options are available if the expedition returns late.",
            ),
        ],
    },
}
