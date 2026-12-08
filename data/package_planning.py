"""Planning outlines for packages awaiting their separate research phase."""


def plan(summary, budget, *visits):
    return {"summary": summary, "budget": budget, "visits": visits}


PACKAGE_PLANNING = {
    "IR1": plan(
        "Use Isfahan as the first base and Shiraz for the second. Give the road leg its own time and keep the last night near the Isfahan gateway.",
        "Ask for one estimate for the city stays, road transfers, a Persepolis guide and admissions. Quote any private vehicle separately.",
        "Start around Naqsh-e Jahan Square. Use a separate outing for the bazaar or riverside so the first day can flex after arrival.",
        "Choose one garden and one evening market walk. Use Shiraz as the overnight base for the Persepolis outing.",
        "Reserve a block for the ruins and a guide if wanted. Check opening hours and schedule the road return while there is daylight."
    ),
    "IR2": plan(
        "Stay in one Tehran hotel for this short food and heritage route. Group the southern sights and visit Tajrish on a separate outing.",
        "Quote local transport, three nights, palace tickets and meals. Ask what tastings a guided walk includes.",
        "Meet near an agreed bazaar entrance. Save time to try bread or tea and confirm the return route before exploring the lanes.",
        "Pick the palace buildings you want to see. Check separate hall ticket categories and leave time around the courtyard.",
        "Walk the market and choose a meal with time to return to the hotel. Keep the airport transfer separate from the market outing."
    ),
    "IR3": plan(
        "Split the stay between Kashan and Yazd, using Yazd for the Meybod outing. Confirm passenger service at Kashan before fixing the arrival and return.",
        "Price the hotels and desert road legs together, including the return to Kashan. Compare a timed heritage ticket and any guided village visit separately.",
        "Pair one historic house with a bazaar walk. Save a separate outing for a garden or an extra night if the journey is delayed.",
        "Base near the historic lanes. Plan an unhurried walk for courtyard houses and windcatchers, then leave free time for a rooftop viewpoint if accessible.",
        "Choose one pottery or heritage stop in Meybod. Return to your base early enough to prepare for the Kashan departure leg."
    ),
    "IR4": plan(
        "Treat this as a guide-led mountain itinerary with acclimatization, rest and weather days. Allow separate transfers between the two mountain areas and Masuleh.",
        "Request an operator itinerary and itemized quote for permits, acclimatization nights, transport, guide, equipment and support.",
        "Set the Damavand section with a licensed guide. Establish the permitted approach, rest days, turnaround criteria and alternate plan for your group.",
        "Allow a transfer day and reassess weather and trail conditions at the next base before committing to an outing.",
        "Use Masuleh for a gentler village visit. Confirm steps, road access and the overnight location before the return to Tehran."
    ),
    "IR5": plan(
        "Start in Shiraz and use Bandar Abbas as the mainland base for the Gulf islands. Leave a mainland overnight before the return to Shiraz.",
        "Quote the long overland legs, island ferries, guides and stays. Confirm which meals and optional trips each operator includes.",
        "Use Shiraz for a courtyard or garden visit and a market meal before the long coastal transfer.",
        "Settle in, identify the ferry pier and check both island services before confirming island accommodation.",
        "Leave time for one landscape outing and one community stop. Arrange a licensed local driver if your route leaves the main town.",
        "Choose a shore or geology outing with local guidance. Keep the return ferry flexible around marine conditions."
    ),
    "IR6": plan(
        "Use four city bases on this long circuit. Reserve travel days between them and include time for the final return to Tabriz.",
        "Compare intercity travel, hotels, guiding, heritage tickets and meals as separate lines. Check the final gateway journey before buying separate tickets.",
        "Start with the covered bazaar and leave a day for a second city visit or rest before the southbound departure.",
        "Give the central square and craft lanes separate blocks from the riverside and bridge areas.",
        "Explore the historic centre on foot from your accommodation if accessible. Reserve a slower day ahead of the next transfer.",
        "Choose a garden, market and optional nearby heritage excursion. Keep enough time to get back to Tabriz."
    ),
    "TR1": plan(
        "Stay within easy reach of the Old City. Group the nearby heritage stops and allow a separate half day for each side of the water.",
        "Price four nights, local transit and any mosque-area or museum admissions. Compare a public ferry fare with a paid sightseeing cruise.",
        "Start in Sultanahmet Square. Pick the timed interior visits in advance and allow for security, visitor restrictions and prayer times.",
        "Enter the bazaar from a known gate. Walk a few lanes at a time and use a market meal as a break between heritage outings.",
        "Confirm both embarkation and return piers. Use a departure with an indoor option if weather is uncertain.",
        "Explore on foot around Galata and reserve uphill transfer time or a shorter option if stairs are difficult."
    ),
    "TR2": plan(
        "Use one Cappadocia base near Göreme. Keep flexible mornings for a balloon booking and arrange the valley transfer separately.",
        "Quote five nights and valley transport. Ask about balloon cancellation terms, park or museum admissions and the price of a guide.",
        "Choose a short viewpoint or outdoor museum visit. Keep the first suitable morning flexible if booking a balloon outing.",
        "Plan a village walk and book any castle entry separately. Confirm steps and steep sections before choosing your route.",
        "Arrange drop-off and pickup for the selected Ihlara section. Allow time for river paths, an optional meal and the drive back."
    ),
    "TR3": plan(
        "Use one base per city and keep time for road travel between the food stops. Allow for the final return to the Gaziantep terminal.",
        "Compare three city stays, intercity driving and any food guiding. Price planned tastings and admissions separately.",
        "Start with a market lane, a bakery stop and one sit-down meal. Leave room for a museum visit if hours work.",
        "Use separate blocks for the old market and a meal. Check the meeting point and the onward vehicle before the next travel day.",
        "Choose a walk in Old Mardin and take time over a meal. Arrange drop-off close to your lodging if the stepped streets are difficult."
    ),
    "TR4": plan(
        "Divide the coast into three bases. Choose short trail sections with an end pickup and keep a day for sea or trail closures.",
        "Itemize accommodation, trail transfers, baggage, guiding and optional boat trips. Ask for current entrance costs at protected sites.",
        "Use Fethiye for an orientation walk and an optional lagoon visit. Confirm the trailhead transfer for the first walking day.",
        "Stay near the town to simplify resupply. Choose a trail segment or boat outing with conditions confirmed by the operator.",
        "Plan one ruins and beach visit in daylight. Confirm the trail and site exit before arranging the long transfer back to Dalaman."
    ),
    "TR5": plan(
        "Use the Çanakkale area for Troy and book separate bases for Ephesus and Pamukkale. Keep a transfer block for the final northwest return.",
        "Quote long-distance travel, local shuttles, site tickets and lodging. Confirm whether an archaeological guide or museum combination is included.",
        "Set time aside for the archaeological grounds. If visiting the museum as well, check whether it has separate admission and transport.",
        "Base close to Selçuk for Ephesus. Use an early visit and check the chosen site gate and onward pickup.",
        "Leave time for the travertines and Hierapolis, including the route between their entrances. Confirm which areas are open to visitors."
    ),
    "TR6": plan(
        "The catalog loop starts and ends in Cappadocia. Plan the eastern legs with separate bases for Nemrut, Lake Van and Ani.",
        "Budget for long road legs, city stays and site tickets. Ask for quotes for Nemrut access and Van boat trips if selected.",
        "Start with the rock-cut sites around your Cappadocia base. Confirm the long-distance departure before adding an optional balloon outing.",
        "Arrange the mountain approach from an appropriate local base. Allow for weather, road status and the time to walk from the drop-off.",
        "Base near Van for lake outings. Confirm the date and pier for any island boat service and build in a shore alternative.",
        "Use a Kars-area stay for Ani and book the outbound and return ride. Keep enough days for the long return to Cappadocia."
    ),
    "MN1": plan(
        "Keep a city base first and arrange a separate Terelj stay. Leave time between returning to Ulaanbaatar and going to the airport.",
        "Compare hotel and ger-camp rates, vehicle hire and park access. Ask what meals, bedding and guide time are included.",
        "Check visitor times at Gandan and plan a short walk nearby. Follow local instructions around prayer and photography.",
        "Give the statue complex its own outing and confirm the onward driver before continuing toward Terelj.",
        "Use a park base for Turtle Rock and a selected walk. Confirm trail conditions and the camp’s meal and transport arrangements."
    ),
    "MN2": plan(
        "Use a guided vehicle between park, ger camp and waterfall visits. Confirm overnight facilities, riding ability and a comfortable return plan.",
        "Quote the driver, fuel, park charges, meals and ger nights. Request a separate price for horses, helmets and any lessons.",
        "Choose a guided wildlife visit and leave time for observing from approved viewing areas. Keep sightings uncertain.",
        "Use Kharkhorin as a culture and resupply stop. Set time aside for a monastery or museum before the next rural leg.",
        "Confirm the track and waterfall access with the driver. Select an easy viewing route if it suits the group better than a longer walk."
    ),
    "MN3": plan(
        "Use a local vehicle and keep flexible blocks between Gobi sites. Confirm a dated Dalanzadgad connection and each camp before booking.",
        "Quote driver, fuel, water, camp meals and access costs. Separate any camel outing from accommodation and transfers.",
        "Choose a short gorge walk with the guide. Confirm conditions before setting off and allow time to return to the vehicle.",
        "Use a camp near the dunes. Reserve time for a lookout and agree on any camel or walking outing that fits weather and ability.",
        "Visit the cliffs from an approved viewpoint and allow time for the drive back toward the gateway."
    ),
    "MN4": plan(
        "Use Kharkhorin and Tsetserleg as bases and save a separate day for the springs. Confirm the Bayankhongor approach and return.",
        "Itemize rural accommodation, food, fuel and driver time. Confirm optional heritage entries and the exact price of a hot-spring visit.",
        "Spend a half day on cultural sites and market supplies. Leave time here for a road buffer before continuing.",
        "Choose local food and a short museum or market visit. Arrange the onward driver before heading out of town.",
        "Confirm the site and facilities for your selected hot-spring stay. Check the road, admission, towel and bathing arrangements."
    ),
    "MN5": plan(
        "Start with supplies in Moron, then split the lake and remote community visits. Allow extra time for weather and the last Moron night.",
        "Price guide, fuel, camp meals and accommodation. Request permission, transport and any contribution or hosting costs for a community visit.",
        "Use Moron for arrival and resupply. Confirm the driver, first camp and return arrangements before leaving town.",
        "Choose a shore base and a short walk or optional boat outing. Keep a spare day if lake weather prevents the planned visit.",
        "Arrange the community visit through a locally approved operator. Confirm permission and access before setting off."
    ),
    "MN6": plan(
        "Plan this as an overland trip with long drives and flexible camp nights. Confirm realistic connections between the central, southern and western areas.",
        "Request a detailed quote for vehicles, drivers, fuel, camps, meals and any required permits. Make contingency nights visible in the estimate.",
        "Start with supplies and a short heritage visit, then check the long drive to the Gobi against road conditions.",
        "Use the dunes as a camp base. Fit one short desert outing around weather and the next westbound departure.",
        "Choose the exact Altai approach with a licensed guide and check permits, trail conditions and the multi-day return plan."
    ),
    "UZ1": plan(
        "Use a single Tashkent base. Group the old-city sights together and leave a separate block for a metro outing.",
        "Quote three nights, city transport, meals and any guided architecture visit or admission.",
        "Start beneath the market dome and leave time for groceries or a meal. Agree a meeting point before anyone heads into different lanes.",
        "Pick the buildings you want to visit and confirm visitor access. Allow time to walk between the courtyards.",
        "Choose a short metro route with a few station stops and confirm the airport transfer before your last night."
    ),
    "UZ2": plan(
        "Use Samarkand and Bukhara as your two bases. Reserve the rail leg early and leave time for the return to Samarkand Airport.",
        "Compare rooms, reserved train seats, transfers and the admissions you select. Price guides and optional performances separately.",
        "Give the Registan its own visit. Choose a separate block for another monument or neighbourhood and allow time for the train station.",
        "Stay near the historic centre where practical. Split the old-city walk over more than one outing and confirm the exact return train."
    ),
    "UZ3": plan(
        "Start around Khiva, continue to Bukhara and finish the visits in Samarkand. Check the long return to Urgench before reserving the last night.",
        "Quote the overland and rail legs, hotels, meals and city-site tickets. Confirm which entries are covered by any combination pass.",
        "Start inside Itchan Kala. Plan one daytime heritage block and leave time for a quieter evening walk.",
        "Stay near the old centre and choose separate blocks for market, courtyard and heritage sites.",
        "Give the Registan and a second site distinct visit blocks. Keep a buffer for the long return to Urgench."
    ),
    "UZ4": plan(
        "Use a confirmed foothill base for Chimgan and Charvak, then plan park access with the local operator.",
        "Compare vehicle transfers, mountain accommodation, meals and guide costs. Ask whether passes or optional equipment are included.",
        "Select a trail with local guidance and leave a weather day. Check footwear, pickup and the turnaround point.",
        "Use a lakeside visit as a slower block between walks. Confirm which shore or viewpoint is accessible on your dates.",
        "Confirm the permitted Ugam-Chatkal approach, transport and guide before setting off. Preserve time for the Tashkent return."
    ),
    "UZ5": plan(
        "Use Nukus as a hub for the outlying heritage and former shore areas. Price private or shared vehicles for each long day.",
        "Separate driver, accommodation, museum or site admission and meals. Ask whether any overnight detour changes the vehicle charge.",
        "Confirm museum opening times and meet your driver before leaving the city for the farther stops.",
        "Plan a former harbour visit with a local explanation. Confirm road conditions, transport and whether an overnight is worthwhile.",
        "Choose a heritage viewpoint with your guide and keep enough time to return to the Nukus gateway."
    ),
    "UZ6": plan(
        "Use Kokand and Margilan for the valley portion and separate bases in Samarkand and Bukhara. Reserve time to return east to Kokand.",
        "Itemize food tastings, workshop visits, selected admissions, hotels and reserved intercity travel. Quote the last transfer separately.",
        "Pair the palace area with a market meal and confirm the onward ride before leaving your Kokand base.",
        "Arrange a workshop visit and leave time for the market. Confirm what the workshop or tasting includes.",
        "Choose one main heritage site per outing and save space for market and meal stops.",
        "Plan a slower old-city food day and book the multi-leg return toward Kokand before the final evening."
    ),
    "CN1": plan(
        "Use one Beijing base and keep separate days for palace, wall and park visits. Give Mutianyu a full outing including the transfer.",
        "Quote five nights, metro, the wall transfer and reserved admissions. Confirm shuttle and cable-car charges separately.",
        "Check ticket name and time-window requirements. Allow security time and choose an exit that suits your onward route.",
        "Reserve return transport and choose a wall section that fits your group. Confirm steps, weather and the operating status of optional lifts.",
        "Plan a park visit and check which halls require separate admission. Keep the remaining time for a meal or airport preparation."
    ),
    "CN2": plan(
        "Base in Shanghai for the city sights. Decide whether Hangzhou is a day trip or an overnight, with time to return to Hongqiao.",
        "Compare reserved rail, city transport, hotel nights and garden entry. Keep boat tickets and optional meals separate.",
        "Choose a waterfront stretch with views across the river. Allow time for the walk back to the station.",
        "Check the garden’s timed admission and choose a separate market or tea stop nearby.",
        "Choose a short stretch of the West Lake shore or causeway. Book a return train with a buffer before departing Shanghai."
    ),
    "CN3": plan(
        "Use Chengdu for the panda visit and the Leshan outing, then move to Xi’an. Keep time for the return to Chengdu.",
        "Price long-distance tickets, hotels, admission reservations and station transfers. Quote optional guiding separately.",
        "Choose the admission gate and allow time for walking between areas. Confirm advance tickets and any onsite shuttle.",
        "Plan a dedicated transfer and choose your visit route. Compare access and fees for a walk and any optional river viewing.",
        "Use a city base for a market or wall visit. Leave a separate day for the Terracotta Army.",
        "Reserve the desired museum entry and confirm your round-trip transport. Recheck the long return to Chengdu."
    ),
    "CN4": plan(
        "Split the route into Guilin, Yangshuo and Zhangjiajie bases. Plan the longest transfers first and keep a return buffer near Guilin.",
        "Compare intercity tickets, hotels, park access and optional boats or lifts. Check what any package ticket includes.",
        "Choose a city or riverside outing and confirm your onward departure with enough time for luggage.",
        "Consider a village, short river visit or cycling route with local guidance. Quote optional raft or equipment hire separately.",
        "Choose a manageable section of the national forest park each day. Check pass rules, park shuttles and lift operation."
    ),
    "CN5": plan(
        "Use three bases on this long route. Check rail or air connections between them and keep a separate reserve for the return to Kashgar.",
        "Compare long-distance tickets, guide and site fees, city lodging and transport. Quote any optional desert outing separately.",
        "Start with the old-city streets or market. Verify visitor access and allow time to reach the next departure station.",
        "Choose one oasis or heritage outing with a driver. Plan around local heat and confirm the next lodging or rail leg.",
        "Decide between a dune visit and a reserved heritage visit for different blocks. Settle the long return to Kashgar before adding extras."
    ),
    "CN6": plan(
        "The listed circuit runs Xi’an, Chengdu, Lijiang and Shanghai before returning to Xi’an. Reserve the longest segments and keep a final gateway buffer.",
        "Compare intercity tickets, baggage, city hotels, day tour and admission costs. Confirm whether separate airport connections are needed.",
        "Use a first city block for an old quarter or wall visit. Price a longer heritage outing separately.",
        "Select a neighbourhood food outing and a separate optional admission. Confirm your departure for Yunnan.",
        "Start slowly in the old town and consider a nearby village outing when settled. Confirm mountain or lift access if planning it.",
        "Fit the riverfront and a different neighbourhood into separate outings. Leave time for the Xi’an return."
    ),
    "EG1": plan(
        "Use a Cairo or Giza base and reserve separate days for the plateau and museum. Allow road time to and from Sphinx Airport.",
        "Quote four hotel nights, the airport legs, guide, museum and plateau entries. Ask which pyramid interiors cost extra.",
        "Choose a plateau entrance and decide which viewpoints to visit. Confirm site admission and any separate interior ticket.",
        "Check the museum’s dated ticket and entry time. Set aside a focused visit rather than combining it with the entire plateau.",
        "Walk the market from a clear meeting point. Leave time for a meal and the airport-side transfer for the next day."
    ),
    "EG2": plan(
        "Plan the itinerary around a dated cruise or separate Nile-side stays. Verify the Edfu landing and the transfer from Aswan back to Luxor.",
        "Ask what the cruise includes for meals, site transport and guides. Compare temple admissions and the return transfer as separate costs.",
        "Select East Bank and West Bank outings around the embarkation time. Confirm which site entrances or ferries you need.",
        "Ask where the boat docks and how the temple transfer works. Keep the walking option and departure time in view.",
        "Choose a river or temple visit and confirm separate boat hire if needed. Keep time for the long return to Luxor."
    ),
    "EG3": plan(
        "Use a Cairo base for the market and café visits. Check whether Alexandria fits as a long day trip and reserve the airport buffer separately.",
        "Quote Cairo nights, intercity seats, local transport and meals. Price an optional guide or museum ticket on its own.",
        "Arrange a clear meeting point and build the visit around a few food stops, with market time between them.",
        "Choose a neighbourhood walk and a meal around Zamalek. Confirm the departure station for the coast outing.",
        "Choose one waterfront and one food stop. Reserve a return service that leaves enough time for the Cairo departure."
    ),
    "EG4": plan(
        "Use separate blocks for shore, mountain and marine outings. Choose a licensed operator and keep weather and post-dive rest days flexible.",
        "Quote transfers, lodging, guide and marine fees. Separate gear, diving, insurance and any required operator or site permits.",
        "Settle in Dahab and choose a shore outing or certified marine activity. Confirm equipment and meeting point before booking.",
        "Confirm current access and guide arrangements for Mount Sinai. Set aside rest time before and after the planned ascent.",
        "Confirm reserve access, boat or shore entry and weather with the operator. Arrange the required interval before flying when diving."
    ),
    "EG5": plan(
        "Make Bahariya and Siwa separate stays and leave time for the long desert crossings. Plan the Alexandria visit before the Sphinx Airport return.",
        "Request a current itinerary and quote that separates licensed vehicles, desert stays, meals, park access and local guiding.",
        "Use Bawiti as the planning base. Confirm your guide, desert departure and resupply before leaving the oasis.",
        "Use a permitted desert outing with an operator. Confirm whether nights are camped or in town and what water and meals are covered.",
        "Choose one oasis and one heritage outing. Check the long westbound and coastal connections before setting out.",
        "Leave time for a short coastal stop and arrange the final transfer back to the Sphinx gateway."
    ),
    "EG6": plan(
        "Begin and end near Alexandria. Use separate stays in Luxor and Aswan, with Abu Simbel as a planned outing from the south.",
        "Compare the long intercity legs, hotels, temple entry, local guides and any boat hire. Leave a separate budget line for the Alexandria return.",
        "Use a coastal base to orient and select a heritage or waterfront visit. Verify the next long-distance departure.",
        "Split temple visits between banks or days. Confirm site tickets and the crossing or vehicle needed for each.",
        "Group shorter river visits and book the Abu Simbel departure before adding optional sites.",
        "Check entry times, guide and road transfer. Plan a buffer in Aswan before starting the multileg return to Alexandria."
    ),
}
