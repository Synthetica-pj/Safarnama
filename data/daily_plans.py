"""Suggested day plans in catalog order. Each text line describes one day."""


def days(text):
    return tuple(line.strip() for line in text.strip().splitlines())


DAILY_PLANS = {
    "PK1": days("""
        Arrive in Gilgit and settle near the gateway. Use the afternoon for a relaxed meal and a road briefing with the guide.
        Follow the highway south to Chilas, with daylight stops where the driver can safely pull off. Leave the afternoon free if the rock carvings are inaccessible.
        Drive back through the Gilgit area toward Karimabad. Stretch your legs in the bazaar after check-in and look for somewhere close to eat.
        Tour Baltit Fort and look down toward the terraced villages. Give the lanes below the fort a separate walk after lunch.
        Spend the morning at an established Attabad Lake viewpoint. Compare the shore visit with an optional boat outing and confirm what the boat fare covers.
        See the Passu Cones from an established viewpoint. Leave time for lunch and the drive back to your Gilgit hotel that afternoon.
        Have breakfast, check out and allow time for the ride to the Gilgit terminal. Keep a road alternative with the operator if the regional service is disrupted.
    """),
    "PK2": days("""
        Drop bags in Lahore and enter the Walled City near Delhi Gate. Walk toward the Wazir Khan area and pause for a lunch or tea stop between the busy lanes.
        Spend the morning at Badshahi Mosque, with time for the courtyard and the red sandstone entrance. Plan the rest of the day around visitor and prayer hours.
        Explore Lahore Fort’s public courtyards in the morning and check which interiors have separate tickets. Choose a Fort Road Food Street restaurant for dinner and agree a pickup point before settling in.
        Try a Punjabi breakfast near your hotel if departure timing allows. Collect bags and set out for the Lahore terminal with a buffer for city traffic.
    """),
    "PK3": days("""
        Check in after reaching Skardu. Walk near the accommodation if you have daylight, then confirm the first road pickup with your host.
        Take a gentle town walk and check layers, water storage and any gear needed for the Deosai outing. Keep the evening quiet after arrival.
        Use a Skardu viewpoint in clear weather or make this a weather buffer. Buy the snacks and water you want for the next two day trips.
        Visit Lower Kachura after checking day access and the pickup gate. Spend time by the shore before the drive back to your hotel.
        Choose another accessible lake outing with your driver, or use the day to rest. Confirm the Deosai approach before committing the next morning.
        Use a suitable vehicle for the open Deosai approach. Choose short stops in daylight with the operator and return to a lower-elevation base afterward.
        Keep a second chance for Deosai if roads delayed yesterday’s plan. If the plains are unavailable, use a lower-valley visit with a dependable return.
        Transfer to Shigar and visit the fort if it is open. Ask about the public or guided areas and keep time for lunch near your base.
        Give Shigar Valley a slower outing and time for photos, then return to Skardu. Confirm the terminal pickup before settling in.
        Check out with breakfast and bags ready for the driver. Leave a terminal buffer and keep any necessary return arrangements flexible.
    """),
    "PK4": days("""
        Meet the driver in Peshawar and confirm the Swat lodging area. Use a short stop near your base if the arrival leaves time.
        Transfer into the Mingora–Saidu Sharif area. After check-in, find a nearby meal and agree tomorrow’s pickup location.
        Choose a public heritage visit around Saidu Sharif. Give the site a full block so transport and access checks fit without rushing.
        Take a second short Swat outing in clear weather or use the day to recover from delays. Confirm road access to Kalam before packing.
        Follow the approved road up to Kalam and settle in. Keep the evening free and check where your driver can reach the lodging.
        Choose a walk close to Kalam where the guide confirms road, trail and river conditions. Stop for tea or lunch before the return.
        Descend from Kalam and stage for the longer Chitral leg. Agree the stops and overnight plan with the operator before setting out.
        Dedicate the day to the road toward Chitral. Keep scenic stops brief so the driver can approach the destination in daylight.
        Give Chitral town an easy day on foot. Choose a public viewpoint or market visit and factor in a rest break at the accommodation.
        Confirm the valley community visit, vehicle access and local expectations. Keep free time for a meal in town while the driver checks the route.
        Visit a public part of Bumburet and the cultural museum if open. Ask permission for photographs and allow time to hear local context.
        Take a final short valley walk if access permits, then begin the return. Break the long drive overnight as arranged with the operator.
        Continue toward Peshawar with time for the terminal transfer. Make departure arrangements that can absorb a road delay.
    """),
    "PK5": days("""
        Settle in after reaching Islamabad. Confirm whether bags travel with you to Taxila or stay at the accommodation for the day.
        Start at Taxila Museum and choose one archaeological site afterward. Group the stops by proximity and check how individual tickets work.
        Give a different Taxila site a second look if access allows. Spend the evening preparing for the longer road journey.
        Travel to Lahore and check in before planning a short dinner outing. Save the more involved sites for a fresh morning.
        Pair Lahore Fort with the Badshahi Mosque area. Allow separate time to enter each site and stop for lunch before moving on.
        Explore Walled City lanes in daylight and take a sit-down Punjabi meal. Choose a known gate as the pickup point.
        Revisit a Lahore favorite or save the day for a changed opening. Confirm bags, transport and arrival plans for Multan.
        Use the day for the journey south to Multan. Keep the evening close to the hotel and check the route to the shrine area.
        Visit the Shah Rukn-i-Alam precinct and allow time to understand the shrine setting. Follow local guidance for entry and photographs.
        Walk a short bazaar circuit and try a local lunch. Leave time to buy supplies and prepare for the Sindh leg.
        Drive toward the booked base near Larkana. Buy water on the way and confirm where the driver will meet after the archaeological visit.
        Visit Mohenjo-daro early and allow separate time for the site museum if open. Carry water and build in shaded rests.
        Use a reserve morning for whichever part of the site weather or access delayed. Get ready to start the long return north.
        Take the first booked leg toward Islamabad. Leave space between the road or rail connection and the overnight check-in.
        Finish the longer return segment and stay near a dependable terminal transfer. Use a quiet evening to pack after reaching Islamabad.
        Check out and reach the Islamabad terminal with room for traffic and check-in. Keep your overnight and transport confirmations handy.
    """),
    "PK6": days("""
        Reach Skardu and meet the trek operator at the agreed hotel. Keep documents and your essential kit accessible through check-in.
        Attend the operator briefing, review permits and emergency arrangements, and lay out equipment for a joint gear check.
        Keep a reserve day in Skardu for delayed arrivals and porter handovers. Confirm what the operator can supply before buying replacements.
        Ride the operator-approved road approach to Askole. Agree luggage handover and the first camp before the vehicles leave.
        Begin the staged approach at the guide’s pace. Confirm the first camp and practice the routine for water, bags and meals.
        Follow the leader’s staged camp plan and keep warm layers reachable during breaks. Report how you are feeling at the evening check-in.
        Use the approach toward the Paiju staging area when the plan allows. Check tomorrow’s departure and make today’s equipment adjustments at camp.
        Keep the scheduled rest or acclimatization block flexible with the guide. Attend the daily briefing about weather, trail conditions and the next camp.
        Continue toward the Baltoro corridor on the chosen staged route. Allow extra time between agreed breaks when the surface slows the group.
        Follow the approved camp sequence toward the Urdukas area or its approved alternative. Discuss the following day with the leader before settling.
        Move toward Concordia where conditions permit and settle at the camp designated by the guide. Keep photography to areas cleared by the team.
        Rest or take a short supervised outing only if the leader approves it. Review the base-camp decision with the whole team at camp.
        Attempt the supervised K2 Base Camp outing only with the guide’s clearance. Agree the turnaround point and leave time for the return to camp.
        Begin retracing the Baltoro route on the operator’s camp plan. Keep the first return stage conservative after the longer outing.
        Continue toward a lower camp. Check boots and socks at rest stops and flag equipment issues before the next morning.
        Stay with the guided group through the next descent stage. Keep personal items packed so the baggage team can move on schedule.
        Move onward through the permitted return camps. Use evening briefing time to confirm any changes to the final foot or vehicle stage.
        Complete the planned foot approach toward the roadhead, with the exact stop set by the guide. Keep driving plans flexible if the trail is slow.
        Stage at the road pickup and return toward Skardu when the operator confirms access. Reserve the hotel check-in for after the vehicle leg.
        Use the Skardu buffer to recover, sort returned kit and confirm the next connection. Leave the rest of the day available if the return ran late.
        Check out after confirming transport from Skardu. Use the operator’s contingency arrangements if weather affects the gateway.
    """),
    "SA1": days("""
        Arrive at Jeddah and complete the transfer to your permitted accommodation in Makkah. Keep check-in and an evening meal flexible.
        Give the day to the worship arrangements you have confirmed and time to rest between outings. Agree a nearby meeting point with your group.
        Keep a second unhurried worship day. Plan meals and rest close to the hotel and check any appointment requirements for your travel dates.
        Use the morning for prior arrangements before the booked transfer to Madinah. Check arrival pickup and hotel drop-off in advance.
        Spend time near the mosque area according to your permitted access. Give the group a separate rest and meal block.
        Keep the day available for your confirmed appointment if you have one. Check documents, bags and the plan for returning toward Jeddah.
        Drop luggage at the Jeddah hotel, then walk the public streets of Al-Balad. Save an interior visit for confirmed opening hours.
        Leave time for the Jeddah terminal transfer and check-in after breakfast. Keep any last shopping within walking distance of the hotel.
    """),
    "SA2": days("""
        Settle in after reaching Jeddah and take a short orientation walk if time allows. Pick a known entrance for tomorrow’s visit to Al-Balad.
        Explore the old lanes and look up at the wooden balconies. Choose one heritage house with confirmed visitor hours before stopping for lunch.
        Walk an accessible stretch of the Corniche, then compare fish by weight and preparation cost at the market. Leave time for the meal.
        Fit in the fish market only if you moved yesterday’s outing and the terminal transfer allows. Collect bags before crossing town.
    """),
    "SA3": days("""
        Arrive in AlUla and settle near your chosen base. Use daylight for a first look nearby and confirm where the booked tours start.
        Walk a public Old Town or oasis route. Leave enough time to compare shade, terrain and how far you want to walk.
        Take the booked Hegra tour and allow time for the ticket check and meeting point. Keep the afternoon free after seeing the carved tombs.
        Visit Elephant Rock from the public viewing area. Choose your arrival around the published opening hours and agree on the return pickup.
        Join the booked Dadan and Jabal Ikmah outing, with time at the meeting point before departure. Keep the evening open for packing.
        Check out and leave for the AlUla terminal with time for the road and check-in. Keep any extra visit close to your lodging.
    """),
    "SA4": days("""
        Arrive in Riyadh and settle at one city base. Check the location of tomorrow’s pickup and keep your first meal nearby.
        Visit At-Turaif with the necessary access arranged. Save time to read about the district before exploring its public route.
        Choose a separate nearby Diriyah outing if open. Keep a meal break before returning to the city hotel.
        Use a flexible day in Riyadh to shift an interrupted heritage visit or rest. Check museum hours while it is easy to change plans.
        Give the National Museum a focused gallery visit. Pick the displays you most want to see and take breaks between them.
        Choose an easy city visit or a second gallery block if the museum is open. Allow for separate exhibition entry where applicable.
        Take a shorter urban outing or use the day as a museum closure fallback. Confirm the desert operator before the evening ends.
        Choose this or another suitable day for the Edge of the World. Follow the operator’s confirmed access and use only approved viewpoints.
        Keep a road or weather reserve for the desert visit. If yesterday was suitable, choose a lower-intensity city activity and a long meal.
        Leave time for a final scheduled outing or rest. Confirm the next hotel or terminal transfer before checking out.
        Finish any needed return positioning across Riyadh. Keep a hotel near reliable transport if the terminal journey will start early.
        Use the final day for the gateway transfer. Allow for city traffic and keep valuable documents separate from checked bags.
    """),
    "SA5": days("""
        Arrive in Abha, collect luggage and check in with the operator. Keep the first meal close to the hotel.
        Walk a small section of Abha and choose a market or cafe stop. Give everyone time to settle before the highland outing.
        Take the established highland viewpoint in clear conditions. Ask where there is an easy route for anyone who wants a shorter walk.
        Use a reserve day for reduced visibility or take an easier city outing. Check road and museum access for Rijal Alma.
        Explore the stone buildings along the visitor route at Rijal Alma. Make time for the museum if it is open.
        Use the spare block for a changed opening or road conditions. Confirm the planned vehicle and next overnight in Jazan.
        Drive down to Jazan and settle into your coastal base. Work out where to get supplies ahead of the ferry.
        Take an easy coastal walk with a shaded meal break. Keep the afternoon open for errands and weather checks.
        Confirm boarding, documentation and baggage for the Farasan connection. Stay within convenient reach of the port.
        Board the confirmed service and settle on the islands. Check the host’s directions and keep the first walk close to the accommodation.
        Choose one public island outing with enough time for the road transfers. Take a slow meal break before returning to the same base.
        Use a licensed operator for an optional water outing if conditions allow. Keep a land visit ready in case the outing is canceled.
        Take the confirmed return sailing and stay on the mainland. Leave the rest of the afternoon for a late crossing.
        Reposition toward Abha with time for the inland road. Confirm your hotel and terminal pickup on arrival.
        Keep breakfast and checkout close to your departure plan. Check the drive to the Abha terminal while the driver is available.
    """),
    "SA6": days("""
        Arrive in Madinah and settle close to your planned city visits. Review which places suit your group’s visitor access.
        Choose a light orientation outing in Madinah. Keep a sit-down meal and rest period between walks.
        Give a second accessible place its own time. If members of the group have different appointments, agree an easy place to reunite.
        Use the morning to confirm the long road leg and accommodations. Leave the afternoon open for a missed visit or rest.
        Travel to AlUla and check in near your first outing. Confirm how your group will reach Old Town from the base.
        Walk open areas of Old Town and spend time around the mud-brick buildings. Leave a separate stop for refreshments.
        Choose an open oasis path with a manageable return distance. Keep the rest of the day near the lodging after the walk.
        Take a prebooked heritage outing if it suits your group. Use the free block for a second short Old Town visit if no tour is booked.
        Reserve time for a changed tour or later departure. Pack and confirm the driver’s handover for the eastbound leg.
        Give the day to the transfer to Riyadh. Keep check-in and a late meal flexible.
        Settle after the long journey. Choose an easy local outing only if yesterday’s road travel ended on schedule.
        Visit a Riyadh museum and focus on a few galleries. Get the published hours before arranging the ride.
        Spend a separate day at an open heritage area or market. Leave time for a meal and the return into the city.
        Keep a flexible city day for closures and rest. Confirm arrangements for the Al-Ahsa base and next pickup.
        Transfer toward Hofuf and settle near your chosen oasis visits. Ask the guide to confirm the exact public sites for your date.
        Explore a public oasis component, with time to understand the irrigation and palm landscape. Agree pickup before beginning the walk.
        Give a local market and meal a separate outing. If you are visiting Al-Qarah, allow a separate block for the visitor route.
        Use the remaining oasis day for a missed visit or last nearby lunch. Prepare for the long return west.
        Begin the return toward Madinah with any overnight and rest stops confirmed. Keep fixed evening commitments off the schedule.
        Finish the return journey and settle near dependable terminal transport. Use the buffer if the road itinerary ran long.
        Check out and take the confirmed Madinah transfer. Keep the last morning available for the terminal and your group’s departure arrangements.
    """),
    "MV1": days("""
        Arrive at Velana and continue to the capital side if the connection is suitable. Keep dinner close to your accommodation.
        Spend the morning around the harbor and market. Choose a museum visit or mosque exterior for the afternoon and check visitor rules before entering.
        Transfer to Maafushi and settle into the guesthouse. Walk the village, then visit the designated beach if conditions allow.
        Visit Guraidhoo for a short harbor and village walk. Return on the verified connection and spend the night near Velana.
        Take the arranged terminal transfer with a full check-in buffer. Use any spare time for breakfast near your lodging.
    """),
    "MV2": days("""
        Reach Velana and check the pier and baggage instructions for Maafushi. After check-in, walk the village and keep the evening easy.
        Spend the morning on a beach walk, then meet the operator to discuss water confidence, equipment fit and the forecast for the week.
        Make the inter-island journey to Dhigurah and settle within easy reach of the village. Save the remaining daylight for a short orientation walk.
        Explore the shore and compare the village with the designated beach. Confirm the boat meeting point and ask about the protected area rules.
        Use an authorized operator for the Ari Atoll outing if conditions allow. Follow the crew’s wildlife and water instructions and keep sightings uncertain.
        Keep the day free for rest and follow the dive operator’s required post-dive travel interval. Take the confirmed connection toward Velana when scheduled.
        Leave enough time for the final pier-to-terminal transfer and luggage. Keep your last morning clear of water excursions or extra island crossings.
    """),
    "MV3": days("""
        Meet the resort transfer at Velana and allow time for its baggage process. Settle in before planning the first shore visit.
        Take an easy walk around the resort island and identify the areas the staff recommend for shore access. Leave the hottest part of the day free.
        Choose one optional activity with its cost and conditions confirmed. Ask the resort about checkout and the following day’s inter-atoll arrangements.
        Use the day for the booked connection to Baa Atoll. Keep an easy meal and short orientation walk near your next stay.
        Choose an accessible island visit or shoreline walk near the Baa base. Leave time to ask the host about the marine area.
        Spend the day at a slow pace and confirm guide, slot and meeting requirements for Hanifaru Bay. Agree a shore plan if access changes.
        Join the permitted snorkel only with a confirmed guide and acceptable conditions. Give the rest of the day to rest or the planned land alternative.
        Travel back toward Velana on the verified route. Pick accommodation with a dependable terminal transfer and allow for a late arrival.
        Check out and use the arranged terminal pickup. Leave breakfast and any last errands close to the hotel.
    """),
    "MV4": days("""
        Arrive and settle on the Malé side. Take a short neighborhood walk to find the right pier and a nearby place for dinner.
        Plan the National Museum and mosque precinct around their separate visitor hours. Choose one open interior and explore the surrounding streets on foot.
        Visit the fish market and try a local meal. Confirm the details and baggage allowance for the northern connection before returning to the lodging.
        Travel toward Utheemu and check in near the village. Keep the first afternoon light after the connection.
        Visit Ganduvaru and its grounds if access is available. Allow time for a local explanation of the building and its history.
        Take a village walk where appropriate and ask permission before close photographs. If the next connection requires it, use this day to reposition.
        Spend the day on the confirmed journey to Addu. Settle close to your ground transport and plan an easy evening.
        Give Hithadhoo a separate outing and choose a public walk or meal. Confirm that the ride back matches your chosen stop.
        Visit an accessible heritage area around Gan. Keep enough time to explore at a slower pace before returning via the causeway.
        Use this day for the confirmed return toward Velana, with an overnight in a convenient location. Keep the afternoon open for transfer delays.
        Take the last terminal transfer and leave a buffer for check-in. Keep travel documents accessible in your day bag.
    """),
    "MV5": days("""
        Arrive at Gan and settle in Addu. Give the first evening to a meal near the accommodation and an orientation with the host.
        Choose a public village visit and a short walk. Keep vehicle pickup simple by choosing a well-known stop.
        Explore one accessible heritage or wetland area, according to access and weather. Take time for lunch before returning to base.
        Keep a flexible Addu day for weather or a second walk. Confirm the booked Fuvahmulah connection and luggage arrangements.
        Travel to Fuvahmulah and settle close to your planned outings. Check local transport and meal options with the accommodation.
        Visit a public viewpoint or take a shore walk along the Thoondu area if conditions permit. Give the afternoon to the town or rest.
        Book any marine outing with a licensed operator and discuss suitability and conditions. Use a land-based alternative if the trip does not run.
        Rest and observe the operator’s required travel interval. Collect any equipment from the operator and confirm the Dhigurah connection.
        Allow the day for connections toward Dhigurah. Keep food, drinking water and any essentials handy while waiting between services.
        Walk the village around your lodging and find a place for lunch. Check where the designated beach starts before going farther.
        Give the shore its own slow morning. Keep the afternoon open for a meal and an easy walk close to the accommodation.
        Take an optional authorized marine trip only if the operator confirms sea conditions and the onward schedule allows it.
        Reserve the day for weather, rest and the required no-dive interval. Confirm the connection back toward Gan before checkout.
        Use the first confirmed return leg and overnight as needed near the gateway. Build space between separate services.
        Finish the transfer to Gan and check in with enough time for baggage. Leave the final morning clear of optional activities.
    """),
    "MV6": days("""
        Arrive at Velana and take the confirmed Maafushi connection. Find the guesthouse and eat nearby after checking in.
        Walk the village and harbor and locate the designated beach. Ask the host about local rules and places to eat.
        Spend a morning near the beach with time for lunch in the village. Keep a shaded activity in mind if conditions change.
        Take a slow day for a meal, a different neighborhood walk or an optional shore visit. Stay close enough to return easily.
        Use the spare day to shift an earlier outing or simply rest. Confirm the practical steps for reaching Dhigurah.
        Take the booked route to Dhigurah and settle in a village guesthouse. Keep the evening free after the crossing.
        Get to know the village on foot and plan a nearby dinner. Use the walk to identify where you can refill supplies.
        Explore the designated shore at a relaxed pace. Build in shade, water and plenty of time to return.
        Keep an optional authorized boat outing subject to conditions and availability. Plan a village meal if the sea is unsuitable.
        Save one full day for weather changes or a second unhurried beach visit. Use the afternoon to compare local dining spots.
        Take a short walk near the guesthouse and pack without rushing. Reconfirm the next island connection and pier.
        Follow the confirmed route to Thulusdhoo. Leave the first evening close to the accommodation after check-in.
        Spend a morning in the village and choose a small shoreline walk. Ask your host which stretches are appropriate to visit.
        If you want to surf, discuss instruction and conditions with an operator. Keep a land alternative flexible for the group.
        Leave a spare day for weather or a longer lunch and walk around the island. Check access before heading out.
        Use the last island day for an early meal and a familiar shore visit. Confirm the Malé crossing before packing.
        Return toward Malé and choose a stay near your planned activities. Keep the rest of the day free for a late boat.
        Spend the morning at the market or harbor and try a local lunch. Walk a short route with a shaded break.
        Visit a public heritage site or museum area after checking entry. Save a different café or neighborhood for the return walk.
        Use this day for packing or repositioning toward Velana. Leave any extra city outing flexible around the crossing.
        Make the final terminal transfer with time for baggage and check-in. Keep travel documents ready on departure.
    """),
    "JP1": days("""
        Arrive at Haneda and settle in Tokyo. Find the hotel’s nearest station exit and keep the first meal within easy walking distance.
        Begin around Sensō-ji and walk the neighboring shopping street once the shops are open. Pause for lunch or a Sumida riverside break.
        Find the right Shibuya station exit before exploring the crossing and nearby streets. Book a paid viewing deck only if it fits the schedule.
        Visit Tsukiji Outer Market around the hours of the vendors you want to try. Choose a place to sit and keep the afternoon flexible.
        Explore a small cluster of shops and arcades around Akihabara. Set aside separate time and spending for a café or hobby purchase.
        Keep breakfast close to the hotel and allow for the Haneda connection and station walking time. Collect bags before starting the final journey.
    """),
    "JP2": days("""
        Arrive at Itami and make the confirmed transfer to your first base. Leave the evening free for an easy meal after check-in.
        Walk through Nara Park and set aside time for the Great Buddha Hall at Tōdai-ji. Keep the museum optional and respect the posted guidance around deer.
        Visit Fushimi Inari early and pick a turnaround point before climbing. Leave the rest of the day open for lunch and a short Kyoto neighborhood walk.
        Follow the visitor path around Kinkaku-ji and its pond. Plan a separate lunch stop and return to the same Kyoto hotel.
        Pair Arashiyama’s bamboo paths with the river, leaving time for crowds and the train back. Choose a single nearby place for lunch.
        Try a garden or a quieter second walk in Arashiyama. Keep the latter part of the day available to reposition for an early Itami departure.
        Set out for Itami with enough time for changes, luggage and terminal check-in. Keep any final errands close to the hotel.
    """),
    "JP3": days("""
        Arrive at Haneda and choose an easy first evening within reach of your next departure station. Confirm the route to Hakone.
        Transfer to Hakone and ask about baggage arrangements at your lodging. Take a short neighborhood walk before dinner.
        Choose the Lake Ashi route if the relevant services are running. Use an inland activity if visibility or transport changes the plan.
        Reserve a second Hakone day for weather, a museum or a bath visit. Check individual entry requirements and keep the evening for packing.
        Take the reserved connection to Kyoto. After check-in, locate the local transit stop and plan tomorrow’s route on foot.
        Explore one eastern or central heritage district, with time for temple grounds and a nearby lunch. Keep the outing largely within the same area.
        Choose a second Kyoto district with a different pace, such as a garden and walking lanes. Leave time to collect bags and confirm Osaka travel.
        Visit Osaka Castle’s Main Tower if open, then use a separate evening block for food. Keep the dinner destination easy to reach from the hotel.
        Stop for a market meal if timing allows, then take the reserved Tokyo-bound train. Check in near a convenient Haneda connection.
        Reach Haneda after checkout with enough time for the terminal transfer and check-in. Keep the last morning flexible around luggage.
    """),
    "JP4": days("""
        Reach Matsumoto and settle before exploring nearby streets on foot. Confirm the castle visit and the later bus departure point.
        Visit Matsumoto Castle at the selected entry time. Take a lunch break and explore the grounds around the castle if the weather is suitable.
        Spend a quiet day around the old streets or use it as a closure and transport buffer. Pick up the supplies needed in the valley.
        Take the confirmed Kamikochi connection during the operating season. Check in or store bags and keep the first walk close to the bus stop.
        Give Kappa Bridge and the Azusa River a morning outing. Walk only as far as today’s conditions and your group’s pace allow.
        Take a shorter valley walk or keep the day for weather. Check official path conditions and confirm the onward bus to Takayama.
        Travel to Takayama and settle near your planned walks. Use remaining daylight for a simple orientation along the historic streets.
        Explore the historic lanes with time for a meal and one public interior if open. Save a quieter street for the return.
        Start with a morning market and choose one paid museum or house as an option. Keep the afternoon open for a slower pace.
        Take the reserved bus to Shirakawa-go. Explore the village’s public paths and choose a viewpoint that suits your walking needs.
        Return through Takayama and position near Matsumoto for the departure. Allow time for the bus changes and accommodation check-in.
        Confirm the terminal transfer before leaving the accommodation. Take an early breakfast so the final connection has room for delay.
    """),
    "JP5": days("""
        Reach Sapporo through Okadama and settle into your city base. Keep the evening close to the accommodation.
        Start with a market breakfast and set aside time to compare menus. Spend the remaining morning on an easy neighborhood walk.
        Explore a Sapporo park or central walking route. Choose a nearby café to give the day a comfortable pause.
        Make seafood the focus of one meal and use the rest of the day for a second small city outing within reach of transit.
        Keep a rest or closure buffer and check the next rail or bus connections. Confirm where you will store or carry luggage.
        Transfer to Otaru and choose a short orientation along the waterfront after check-in. Locate the canal before the main visit.
        Give the canal and surrounding streets their own morning. Leave time for lunch and a slower waterfront walk afterward.
        Visit a quieter Otaru neighborhood or an open museum. Use the evening to confirm the longer travel sequence east.
        Begin the journey toward eastern Hokkaido with generous connection windows. Pick an overnight stop that suits the confirmed transport.
        Continue toward the Utoro area and meet your host or operator. Check current access before arranging a wildlife or lake visit.
        Visit an approved Shiretoko boardwalk when it is open. Give the walk enough time for viewpoints and follow site notices.
        Choose an accessible coastal viewpoint or a short outing. Keep the plan flexible if visibility or transport changes.
        Use an authorized guide for a ground route if required, or take a quieter land outing. Confirm the east-to-west return before evening.
        Begin the return from the Shiretoko area, allowing a full transport block. Keep luggage and accommodation plans flexible around connections.
        Finish the longer westbound return and overnight near your chosen Okadama transfer. Save an easy meal close to check-in.
        Allow time for the final terminal ride and check-in. Keep the morning clear of cross-city sightseeing.
    """),
    "JP6": days("""
        Arrive at Itami and settle within reach of your Kyoto connection. Keep dinner and the first walk close to your accommodation.
        Reach the Kyoto base and make one light orientation outing. Check nearby transit and find a place to leave bags on moving day.
        Spend a morning in one Kyoto heritage district, with time for a temple or shrine and the public lanes nearby.
        Choose a garden or market area in a different part of Kyoto. Leave a sit-down lunch and a short transit route back.
        Save a flexible day for rain or a visit that ran over. Use the spare block for a quieter neighborhood walk if the schedule is open.
        Make a final short Kyoto outing before packing. Confirm the Hiroshima rail reservation and station access.
        Transfer to Hiroshima and settle into your next stay. Take a short riverside orientation walk if you arrive in daylight.
        Give Peace Memorial Park and the museum unhurried time. Keep the rest of the afternoon light and available for reflection.
        Choose a different Hiroshima neighborhood or an easy city outing. Allow time for lunch before returning to your lodging.
        Use the city buffer for a changed opening or rest. Verify the connection to Beppu and the arrival route from the station.
        Travel south toward Beppu and check in. Keep the evening easy and check sightseeing arrangements for the next day.
        Take a first outing to open Beppu sightseeing sites. Group visits that use the same transport and include a meal break.
        Choose a second small cluster of Beppu sights if you would like more time. Save the afternoon for a neighborhood walk or rest.
        Book a bath visit if it suits your group and verify the facility’s entry rules. Keep a separate local food outing available.
        Spend a buffer day in Beppu or visit a favorite place again. Confirm rail changes and where to pick up luggage before the Tokyo leg.
        Use the day for the longer journey to Tokyo. Stay near useful transport and plan a simple dinner close to the hotel.
        Spend time in one Tokyo neighborhood around an easy station exit. Choose one main outing and leave time to explore smaller streets.
        Pick a different part of Tokyo for a short outing and a meal. Save the last evening for packing and station planning.
        Keep the day open for a missed Tokyo visit or rest. Reconfirm the return reservation and onward connection toward Itami.
        Travel back toward the Osaka gateway on the confirmed route. Stay close to a dependable terminal transfer after arrival.
        Leave time for the Itami transfer and check-in. Keep luggage collection and breakfast simple on the final morning.
    """),
    "IR1": days("""
        Reach Isfahan and choose an easy meal near the hotel. Keep a short evening walk flexible around check-in.
        Give Naqsh-e Jahan Square a full morning and leave time to compare the surrounding buildings. Spend the afternoon in the craft lanes.
        Take a separate riverside walk or return to a part of the bazaar you missed. Confirm the pickup for Shiraz.
        Drive to Shiraz and settle into your second base. Use the rest of the day for a courtyard or a meal nearby.
        Choose a garden and a separate market visit in Shiraz. Keep time to arrange the Persepolis pickup and the meeting point.
        Give Persepolis an early block, with water and enough time for a guided overview of the ruins. Start the return when arranged.
        Finish the return to the Isfahan gateway or leave from the gateway-side hotel, according to your confirmed transport plan.
    """),
    "IR2": days("""
        Arrive in Tehran and choose a known Grand Bazaar entrance for an orientation walk. Try tea or a bakery stop if time permits.
        Visit the open buildings at Golestan Palace. Decide which separately ticketed halls interest you, allowing time for the courtyard.
        Give Tajrish market a neighborhood visit and a sit-down meal. Leave enough time for the return to your Tehran base.
        Keep breakfast and checkout near the accommodation. Confirm the exact Tehran terminal and allow plenty of time for cross-city travel.
    """),
    "IR3": days("""
        Check the confirmed arrival route into Kashan and settle into your lodging. Locate an accessible market entrance for the next morning.
        Pair one historic house with an unhurried bazaar walk. Use lunch to rest before walking back through the old center.
        Choose a garden or an open second house in Kashan. Keep the afternoon free to check road and accommodation arrangements.
        Transfer to Yazd and choose an easy meal near your stay. Take a short orientation walk in the old lanes.
        Look for courtyard houses and windcatchers along a public heritage walk. Confirm access separately before planning any rooftop stop.
        Keep a slower Yazd day for a different set of lanes and a long lunch. Use shade and return early if the heat builds.
        Take the Meybod outing for one pottery or heritage visit. Confirm your meeting point and come back with time to pack.
        Begin the return toward Kashan and leave time for any road delays. Confirm a convenient overnight near your departure route.
        Use the last morning for the verified departure connection. Keep the return transfer flexible until the gateway arrangements are confirmed.
    """),
    "IR4": days("""
        Arrive in Tehran and meet your mountain operator. Review the transport plan and check required documents before leaving the city.
        Travel to the agreed Damavand staging area. Check hired gear and allow time for the guide’s group briefing.
        Follow the operator’s acclimatization plan and use the first easy outing to assess the group’s pace and equipment.
        Keep the next Damavand stage within your guide’s plan. Discuss reported conditions and the agreed return point before setting out.
        Leave a mountain contingency day for weather or rest. Let the operator settle the outing and camp choices for the group.
        Descend and recover as the guide directs. Confirm the road transfer between the Damavand and Alam-Kuh areas before repacking.
        Transfer toward Alam-Kuh, allowing the day for road travel and a meal after checking into the staging base.
        Choose an operator-approved outing in the Alam-Kuh area. Keep a shorter alternative available if weather or pace changes.
        Use a second weather and rest block near the base. Check vehicles and pickup timing for the next day’s descent.
        Reposition toward Masuleh and settle near the village. Confirm how far the vehicle can go and where to meet it again.
        Walk accessible public lanes in Masuleh and leave time for a meal. Keep stairs and the return climb in mind when choosing the route.
        Travel toward Tehran early using the agreed road plan. Keep the gateway transfer and check-in separate from sightseeing.
    """),
    "IR5": days("""
        Arrive in Shiraz and settle near dining and transport. Keep the first evening easy after the journey.
        Choose a garden or heritage courtyard, then spend a separate block at the market for a meal and an orientation walk.
        Use a slower Shiraz morning for a short neighborhood visit before confirming the pickup for the Gulf coast.
        Spend the day on the road to Bandar Abbas and check in. Find the pier location before buying island transport.
        Verify both island connections in Bandar Abbas and agree on your baggage plan. Give the remainder of the day to town.
        Keep a mainland buffer in case a connection shifts. Walk near the base and stock water before the first crossing.
        Travel to Qeshm and meet the accommodation host. Choose an evening walk and confirm the next day’s local driver.
        Spend daylight on one accessible landscape outing on Qeshm. Keep time for the road return and ask about conditions before leaving.
        Give a Qeshm community visit or village meal a separate block. Ask permission before photographing people and agree the pickup landmark.
        Use a short Qeshm outing or rest day before the next crossing. Confirm the exact pier and allowed baggage.
        Travel toward Hormuz and settle within reach of the harbor. Use the afternoon to plan a public shore or geology stop.
        Explore an accessible stretch of Hormuz with local guidance. Keep a separate return plan if the road or sea changes.
        Leave a second Hormuz day for weather or an unhurried village visit. Confirm the sailing back at the harbor.
        Return to the mainland and settle in Bandar Abbas. Give the rest of the day to rechecking the long inland drive.
        Travel back toward Shiraz and keep the hotel arrival open. Leave any additional stop to the driver’s daylight estimate.
        Transfer to the Shiraz gateway with time for bags and check-in. Keep breakfast near your overnight base.
    """),
    "IR6": days("""
        Arrive in Tabriz and settle into the first city stay. Locate a known entrance for tomorrow’s bazaar visit.
        Explore the covered bazaar in a few manageable sections and stop for tea. Agree on a meeting point if the group splits.
        Choose a second Tabriz outing or revisit a part of the market in daylight. Keep time to arrange the long southbound transfer.
        Start the journey toward Isfahan with the overnight and driver confirmed. Keep stops brief to protect the road schedule.
        Finish the transfer and settle near the central heritage area. Take a short orientation walk only if arrival is early.
        Spend a full block around Naqsh-e Jahan Square. Choose one interior visit after checking entry and time.
        Explore the craft lanes separately from the main square. Stop for a meal and allow time to return before shops close.
        Choose a riverside or bridge-area walk and a quiet meal. Confirm the onward journey toward Yazd after the outing.
        Transfer to Yazd and check in near the historic lanes. Explore the immediate area before dark if time allows.
        Take a public walk in Yazd for windcatchers and courtyard houses. Use a nearby lunch spot for a break.
        Give a second heritage area or accessible public interior a separate visit. Leave room for a different site if access changes.
        Keep a slower Yazd day for a missed visit or rest. Check the Shiraz road pickup and accommodation before packing.
        Travel to Shiraz and make the evening easy after the drive. Choose a courtyard or short walk only if check-in is early.
        Give a Shiraz garden its own morning and plan a nearby lunch. Keep the rest of the day close to the base.
        Spend a second day around the market and older lanes. Set aside time to compare entrances and explore on foot.
        Select an optional nearby heritage outing if transport is arranged. Use the day for a second city visit if the excursion changes.
        Make a last easy Shiraz visit before the long journey north. Confirm the return stages and timing with the operator.
        Begin the planned return toward Tabriz. Keep time open for road stops and late check-in.
        Continue the assigned intercity leg with a large connection buffer. Confirm the gateway-side stay once the arrival time is clearer.
        Finish positioning near the Tabriz gateway and use the day to recover or pack. Confirm the final transfer before dinner.
        Reach the Tabriz terminal with time for the ride and check-in. Keep the morning free of city commitments.
    """),
    "TR1": days("""
        Transfer from Sabiha Gökçen and settle near the Old City. If there is daylight, walk Sultanahmet Square and locate tomorrow’s visitor entrance.
        Choose a timed heritage visit and a Grand Bazaar walk from a known gate. Leave a separate lunch break between them.
        Give the Bosphorus its own morning and check both pier locations before boarding. Stay near the water for a meal afterward.
        Walk Galata and descend toward the shore at your own pace. Use an easier uphill connection if steps are difficult.
        Give the cross-city ride to Sabiha Gökçen a generous buffer. Keep breakfast and bags close to the hotel.
    """),
    "TR2": days("""
        Arrive through Nevşehir and settle in Göreme. Take a short walk to learn the meeting points before the next morning.
        Choose a Göreme viewpoint or outdoor museum visit. Keep any balloon outing flexible according to the operator and the weather.
        Spend a separate block exploring the public lanes and viewpoints around Göreme. Use this morning as a balloon reserve if booked.
        Visit Uçhisar village and choose a castle visit only if stairs and access suit the group. Allow time for lunch nearby.
        Arrange both ends of a selected Ihlara Valley section before walking. Leave time along the river and use the agreed exit.
        Keep a final breakfast near your cave hotel and check the road pickup to Nevşehir. Leave the morning free of additional excursions.
    """),
    "TR3": days("""
        Reach Gaziantep and settle near the food stops. Find an easy place for dinner and pick a market entrance for the morning.
        Walk a set of Gaziantep market lanes, stop at a bakery and make time for a sit-down meal.
        Choose an open museum or a second neighborhood in Gaziantep. Leave the afternoon clear for a food visit and to confirm the driver.
        Transfer to Şanlıurfa and settle near the old market. Keep the evening for a nearby meal and a short walk.
        Give the Şanlıurfa market a morning visit and take a meal break outside the busiest lanes. Keep time to compare shops.
        Choose a second short walk in Şanlıurfa or keep the day as a road buffer. Confirm the Mardin drop-off with the accommodation.
        Travel to Mardin and spend the first afternoon on a short Old Town walk. Check the stepped approach to your lodging.
        Choose another set of Old Mardin lanes and enjoy a longer meal overlooking the town if available. Prepare for the return to Gaziantep.
        Leave early for the Gaziantep gateway with a road and terminal buffer. Arrange the pickup from an accessible street.
    """),
    "TR4": days("""
        Arrive through Dalaman and settle around Fethiye. Meet your operator and confirm how baggage will move between bases.
        Take an orientation walk in Fethiye and pick up supplies. Confirm the first trailhead and check the day’s weather before packing.
        Choose a short walk or the Ölüdeniz lagoon outing if suitable. Keep time to return to Fethiye for dinner.
        Walk an operator-approved trail section with an arranged pickup. Choose an achievable distance based on heat, terrain and the group’s pace.
        Transfer toward Kaş and settle near resupply and dining. Use the rest of the day for a gentle waterfront walk.
        Give a selected Kaş-area Lycian Way stage a full morning. Keep water accessible and return at the agreed point.
        Keep a weather reserve in Kaş or choose one optional authorized sea outing. Leave the afternoon free to recover.
        Walk a second manageable stage or spend an easy day in town. Recheck transport to Olympos before checking out.
        Reach Olympos with time to confirm access and the following day’s pickup. Take a short walk near the accommodation if time allows.
        Pair the accessible ruins visit with time on the beach if open. Confirm where the road pickup meets the public exit.
        Save a second day for a closure or rest, then begin repositioning toward Dalaman as needed. Keep road arrangements flexible.
        Complete the return to the Dalaman gateway with a terminal buffer. Keep the last day clear of trail or sea commitments.
    """),
    "TR5": days("""
        Reach the Çanakkale area and settle near your planned transport. Confirm the exact Troy visit and keep dinner close to the stay.
        Explore the archaeological grounds at Troy with time to see the different layers of the site. Leave a separate slot for the museum.
        Choose the Troy Museum if open and confirm its transport and ticket separately. Keep an easy return to your Çanakkale base.
        Use a coastal or town outing as an easy day near Çanakkale, or move the Troy outing here if needed.
        Begin the road journey toward Selçuk. Keep the overnight and arrival time flexible around the longer coastal distance.
        Settle near Ephesus and confirm the visitor gate for your reserved transport. Spend remaining time on a short village or town walk.
        Give the Ephesus grounds an early visit and allow time for the public route. Confirm separate entry for any optional interior.
        Choose a second heritage stop in Selçuk or an easy meal and market walk. Use this day for Ephesus if access changed yesterday.
        Leave a slower Selçuk day for a missed visit and prepare for Pamukkale. Confirm hotel drop-off and the onward ride.
        Travel toward Pamukkale and settle into your base. Work out which entrance fits the plan for the next morning.
        Visit the open Pamukkale terraces and allow time to see Hierapolis. Follow the marked walking route and use only permitted areas.
        Choose a separate Hierapolis visit or a shorter local outing if you want more time. Keep a closure and weather alternative.
        Start the northwest return at the agreed time. Plan lunch and the overnight around the road distance.
        Complete the return toward Çanakkale and keep an overnight close to the confirmed gateway route. Use the remaining time to pack.
        Head to the Çanakkale gateway with time for the drive and check-in. Keep the morning flexible around the departure.
    """),
    "TR6": days("""
        Arrive in Cappadocia through Nevşehir and settle into your base. Check the road itinerary with the operator over an easy first meal.
        Choose a rock-cut site and give the visitor route a separate morning. Return to the same base for lunch.
        Explore another Cappadocia valley area with a confirmed route and pickup. Set a turnaround point that suits the group.
        Use a flexible morning for an optional booked balloon outing or a public viewpoint. Keep any canceled activity clear of the transfer day.
        Take a final short Cappadocia visit or a rest day and confirm the road stages toward Nemrut.
        Begin the eastern transfer with food, water and a confirmed overnight stop. Keep the day clear of fixed sightseeing.
        Reach the agreed Nemrut base and check the approach with the driver. Consider the permitted walking distance from the drop-off.
        Visit Mount Nemrut when access and weather allow. Give the stone terraces time and arrange to meet the guide at the return point.
        Keep a reserve day near Nemrut or choose a shorter outing away from the mountaintop. Confirm the next road segment.
        Transfer toward Van and take a break before the final drive into the city. Keep dinner close to the hotel.
        Walk a public area along Lake Van and choose a viewpoint accessible to your group. Confirm the relevant pier before booking a boat.
        Give a confirmed island outing a separate day with pickup and return confirmed. Keep a shore alternative if service changes.
        Spend a second Lake Van day near the shore or in the city. Leave time for a meal and supplies for the road.
        Start the next overland stage toward Kars with the route and rest stops agreed. Keep the arrival time flexible.
        Settle near Kars and confirm the ride to Ani. Use the remaining daylight for an easy city walk and dinner.
        Visit Ani’s open ruins and leave time for the paths between structures. Keep to the marked visitor areas and check the return pickup.
        Use a second Kars-area day for weather or a shorter town visit. Prepare the first westbound road stage before dinner.
        Begin the longer trip back toward Cappadocia according to the confirmed operator plan. Check that the overnight buffer still works.
        Continue west with time for road conditions and separate stops. Keep an easy evening and allow for a late check-in.
        Finish positioning near Nevşehir and reconfirm terminal access. Keep this day available if one of the prior road stages ran long.
        Transfer to the Nevşehir gateway with time for baggage and check-in. Keep any final meal near your hotel.
    """),
    "MN1": days("""
        Arrive near Ulaanbaatar and settle into a city base. Take a short walk near the hotel and confirm tomorrow’s transport.
        Spend a morning around Gandan Monastery and follow local guidance inside. Keep a separate block for a nearby lunch and walk.
        Visit the Chinggis Khaan Statue complex and check which areas are open. Leave time for the drive toward the Terelj stay.
        Choose an accessible walk near Turtle Rock or another approved part of Terelj. Check the camp pickup and meal times with your host.
        Return through Ulaanbaatar toward the airport with road and terminal buffers. Leave a city meal optional if the drive is slow.
    """),
    "MN2": days("""
        Reach Ulaanbaatar and review the vehicle and ger-camp arrangements. Keep time to buy supplies before leaving the city.
        Drive to Hustai National Park and check in near the planned visit. Ask about wildlife viewing and a dependable return to the camp.
        Join a ranger-approved Hustai outing and bring time for patient viewing from a respectful distance. Keep afternoon plans flexible.
        Continue to Kharkhorin and use daylight for a short public site or market visit. Rest after the drive.
        Visit Erdene Zuu or a local museum if open and use lunch to resupply. Confirm the next day’s track to the waterfall.
        Take the approved vehicle route to Orkhon Waterfall. Choose an accessible viewpoint and keep any horse outing subject to the operator’s assessment.
        Start the return toward the Ulaanbaatar gateway early. Leave enough space for the rural road, terminal transfer and check-in.
    """),
    "MN3": days("""
        Arrive in Dalanzadgad and meet the driver. Check the water, fuel and first camp arrangements before leaving the town.
        Travel toward Yolyn Am and choose an easy first look at the gorge. Confirm where the vehicle will wait.
        Walk a second short gorge section if the guide confirms conditions. Keep a roadside or town stop as a weather alternative.
        Drive toward Khongoryn Els and settle near the dunes. Use the rest of the day to check the camp facilities.
        Walk to a guide-approved dune viewpoint in suitable weather. Leave time at camp to rest from heat, wind and sand.
        Choose an optional local walking or camel outing if it suits the group. Use the rest of the day for a quiet meal or photos.
        Begin the road journey toward the Flaming Cliffs. Check viewpoint access and where you will sleep before leaving the dunes.
        Visit a permitted Flaming Cliffs viewpoint. Allow time to see the layers and leave loose rock and fossils in place.
        Return toward Dalanzadgad and take an easy town evening. Use the buffer to cover any slower desert road stages.
        Take the terminal transfer after checking your next connection. Keep a late breakfast optional and luggage ready.
    """),
    "MN4": days("""
        Reach the Bayankhongor area on the confirmed routing and meet the driver. Check camp and food arrangements before setting out.
        Travel toward Kharkhorin and settle near your culture and resupply stops. Keep dinner close to the lodging.
        Explore Erdene Zuu if open and give the heritage site an unhurried morning. Ask about access before arranging an interior visit.
        Choose a Kharkhorin museum or a market supply trip. Set aside time for a full meal before the onward drive.
        Transfer toward Tsetserleg and use the remaining daylight for a short walk. Recheck the market and museum options with your host.
        Explore a Tsetserleg market and try one local dish over a sit-down lunch. Give the afternoon to town at an easy pace.
        Choose a short museum or neighborhood visit, then confirm the rural vehicle and bathing arrangements for the springs.
        Take the confirmed drive to Tsenkher Hot Springs. Settle in and check how the facilities work before any bathing visit.
        Use a separate hot-spring or relaxation block if the facilities suit your group. Keep a short land outing available.
        Keep a trail or road contingency day near Tsenkher, with time for an easy walk if conditions are suitable.
        Begin the return toward Bayankhongor with the driver and overnight confirmed. Check the timing of your gateway departure.
        Complete the terminal transfer with daylight and any required baggage buffer. Keep the final stop close to the agreed route.
    """),
    "MN5": days("""
        Arrive at Moron and meet the driver. Check the initial camp and village-visit arrangements before moving away from town.
        Buy water and other supplies in Moron and choose a small outing nearby. Confirm how your bags will move between camps.
        Settle the lake route and check the forecast before leaving. Keep a Moron reserve block if the track is delayed.
        Transfer to the chosen Khövsgöl shore base and get oriented near the accommodation. Ask where an accessible lakeside walk starts.
        Follow an easy public shoreline route with time to stop and look across the lake. Keep a dry afternoon activity available.
        Choose a second shore visit or an optional authorized boat outing if conditions allow. Confirm full return arrangements before boarding.
        Keep a free day near the lake for weather. Use the extra time for rest or a longer meal with a lake view.
        Take a short walk or resupply before the remote leg. Reconfirm the community visit and camping arrangements with the operator.
        Start the approach toward the agreed community area with a suitable vehicle. Give this day to road travel and camp setup.
        Continue on the access route approved by the operator. Keep vehicle, walking or riding stages flexible around local conditions.
        Visit only with community permission and an agreed host. Take time to listen and ask before making photographs.
        Keep a spare community or camp day for weather. Follow the host’s preference for any second visit, meal or craft activity.
        Begin the return toward Moron with supplies packed. Leave daylight for slower tracks and a contingency overnight.
        Reach Moron or the confirmed gateway-side base and recover after the road journey. Check the final connection and baggage.
        Check out and use the agreed terminal transfer. Keep the last morning open for delays from the previous rural stages.
    """),
    "MN6": days("""
        Reach the Bayankhongor area and meet the overland crew. Review camps, fuel and contingency arrangements before departure.
        Start the central leg toward Kharkhorin with daylight stops. Settle near the planned heritage sites at the end of the drive.
        Give Erdene Zuu or the local museum a separate visit. Choose a town meal and gather supplies before returning to camp.
        Recheck the vehicle and gear for the Gobi. Keep an easy Kharkhorin outing as time permits during preparations.
        Begin the long southbound route and use the overnight agreed with your driver. Keep the day free of fixed sightseeing.
        Continue toward the Gobi with planned fuel and water stops. Update your camp on the remaining drive after lunch.
        Reach the Khongoryn Els area and meet the camp host. Check how the group will approach the dunes the next day.
        Give the dunes an early or late outing if the guide approves conditions. Save the midday period for rest and supplies.
        Keep a dune-weather reserve with a short local option. Confirm the longer westbound journey and vehicle handover.
        Begin the first westbound road stage with the verified overnight in place. Keep some food and warm layers inside the vehicle.
        Continue west and use the driver’s planned fuel stops. Leave time to reach camp before dark when possible.
        Use a third staged road day or reserve it for slow tracks. Check the remaining route with the local operator.
        Reach the western staging area and check permits, camping and approved trail access. Keep a quiet afternoon for rest.
        Transfer toward the Altai Tavan Bogd area according to the operator plan. Confirm where the group will camp.
        Choose an operator-approved valley or mountain viewpoint. Keep a shorter option and enough time to return to camp.
        Use a second approved Altai outing or a weather day. Keep the exact route within the guide’s assessment of conditions.
        Leave the mountain area in time for the agreed road pickup. Sort camping gear and confirm the return-stage overnight.
        Begin the multi-day return toward Bayankhongor. Make food, fuel and rest stops where the driver has planned them.
        Continue east with enough flexibility for road conditions. Confirm whether the gateway-side overnight is still practical.
        Finish the return positioning and keep the remaining time for rest and repacking. Check the last gateway connection with the driver.
        Leave from the confirmed Bayankhongor gateway with a full travel buffer. Avoid adding a final rural outing.
    """),
    "UZ1": days("""
        Arrive in Tashkent and visit Chorsu Bazaar if time permits. Walk around the dome, choose a meal and mark a meeting point near the exit.
        Pick the public courtyards and buildings you want to see around Khast Imam. Confirm visitor access and leave time between the sites.
        Plan a short Tashkent Metro route with a few station visits, then stop for lunch above ground. Confirm the terminal ride afterward.
        Keep the morning for breakfast, checkout and the Tashkent airport transfer. Allow time for city traffic and baggage.
    """),
    "UZ2": days("""
        Arrive in Samarkand and settle within reach of your first heritage outing. Keep the evening for a local meal.
        Spend an early block at the Registan and give each courtyard time. Follow with a bazaar lunch if hours fit.
        Pick a separate Samarkand heritage stop and explore the public streets between it and your lodging. Check the train in the afternoon.
        Take the booked rail connection to Bukhara. Allow time for travel from the station and an evening walk near Lyabi-Hauz.
        Start at Lyabi-Hauz and connect a few trading domes and nearby squares. Keep a separate break for lunch.
        Choose a second Bukhara visit or an open museum before taking the confirmed return toward Samarkand as needed.
        Reach the Samarkand gateway with time for all remaining transfers. Keep the last morning free of planned admissions.
    """),
    "UZ3": days("""
        Reach Urgench and transfer to Khiva. Find an accessible gate into the walled city before choosing a place for dinner.
        Walk through Itchan Kala with time around Kalta Minor and the surrounding streets. Choose one paid interior after checking access.
        Give the lanes or another Khiva heritage stop a quieter second day. Reconfirm the long connection to Bukhara from your hotel.
        Use the day for the verified Khiva–Bukhara journey and settle near the historic center. Keep your evening outing short.
        Take a public walk from Lyabi-Hauz through the trading lanes and squares. Plan a sit-down meal between heritage visits.
        Choose an open museum or another area of old Bukhara. Leave time to collect luggage and confirm the train.
        Transfer to Samarkand and check in. Spend the first available block around the Registan if arrival timing suits.
        Give Samarkand a full heritage day around a second landmark and nearby streets. Keep time to prepare for the return.
        Start the planned return toward Urgench with an overnight reserved near the usable gateway route. Leave room for delayed connections.
        Complete the terminal transfer with time for transport and check-in. Keep any final breakfast close to the lodging.
    """),
    "UZ4": days("""
        Arrive in Tashkent and meet your hiking operator. Check layers, transport and lodging plans before moving into the mountains.
        Transfer to Chimgan and choose a short orientation walk near your base. Recheck the weather and accessible trail sections.
        Take a guide-approved walk around Chimgan at a pace suitable for the group. Confirm the return point before starting.
        Choose a second trail or a lower route if weather changes. Leave time for a longer rest and meal afterward.
        Use a Chimgan reserve day for changed access or rest. Confirm the road and exactly where the Charvak stay is located.
        Travel toward Charvak and settle near the agreed shore access. Keep the first walk short and plan a place for dinner.
        Pick a public viewpoint or lakeside walk at Charvak. Factor the return route and time in the sun into your plans.
        Choose a second lake outing or a rest day. Confirm the onward park access and any permit or pickup requirements.
        Transfer toward the licensed Ugam-Chatkal staging point. Check permissions and decide on a shorter alternative with the operator.
        Take the planned park outing only if access and conditions allow. Follow the guide’s routes and leave time for the return.
        Keep a buffer for the park or choose a shorter visit near your lodging. Check the next day’s return transport.
        Return to the Tashkent side and settle within reach of the gateway. Use any spare time for an easy city meal.
        Take the airport transfer with time for traffic, equipment and check-in. Leave the final morning clear of mountain outings.
    """),
    "UZ5": days("""
        Reach Nukus and meet the driver. Keep the first evening easy and note where to buy supplies for the remote days.
        Visit a Nukus museum if open and allow enough time for the galleries that interest you. Keep lunch nearby.
        Explore a smaller part of Nukus on foot and verify the Moynaq vehicle and contingency arrangements with the operator.
        Gather water and food in Nukus and leave the rest of the day for road delays or an earlier closed museum.
        Drive toward Moynaq and meet the accommodation host. Confirm which former shore areas the operator will visit.
        Give the former harbor and visible vessels a daylight visit. Take time to understand how the shoreline changed.
        Compare a public viewpoint with a local history visit if open. Keep any longer desert extension optional and separately arranged.
        Use a weather or vehicle buffer near Moynaq. Keep a short land visit ready if the longer outing does not work.
        Spend a final local morning near the former waterfront or a market. Verify the dry-road route toward the Nukus area.
        Return toward Nukus and settle within reach of Mizdakhan. Rest, resupply and ask the driver about the public entrance.
        Visit accessible Mizdakhan areas at an easy pace. Follow local guidance around the graves and ask before making photographs.
        Save a second Mizdakhan-area block for access changes or a return to Nukus earlier. Arrange the return pickup before setting out.
        Spend the day on a shorter Nukus outing or a missed museum gallery. Keep time for a meal and local supplies.
        Reserve a final road or weather buffer and confirm the gateway-side stay. Use the open time for a town walk if available.
        Collect bags and prepare for the last connection. Keep meals and any remaining errands near your Nukus lodging.
        Reach the Nukus gateway with a terminal buffer. Keep the last morning clear of remote road journeys.
    """),
    "UZ6": days("""
        Reach the Fergana Valley through the confirmed Kokand-area gateway. Settle into your first base and choose a nearby meal.
        Visit Khudayar Khan Palace if open and look closely at the decorative work. Keep a separate block for the courtyard.
        Give a Kokand market and local lunch their own time. Explore the lanes around one known entrance before returning.
        Use a quieter Kokand day for an optional heritage visit or a longer meal. Confirm the transport to Margilan.
        Transfer to Margilan and locate your planned market or craft visits. Spend the afternoon getting oriented around the stay.
        Arrange a public or approved silk-making visit and allow time for questions. Ask permission before photography in the workshop.
        Take a Margilan food outing with a market and a sit-down meal. Compare what you want to try before ordering.
        Visit a second craft or market stop and resupply for the intercity journey. Reconfirm the timing and station pickup.
        Use the day for the confirmed journey toward Samarkand with an overnight if needed. Keep plans flexible between legs.
        Settle in Samarkand and walk near your next heritage visit. Take time to locate entrances and nearby lunch options.
        Give the Registan an unhurried morning and stop for a meal after the visit. Save the other landmark for a second day.
        Choose another Samarkand site or a neighborhood walk. Leave time for the bazaar and any food purchases you can carry.
        Set aside a cooking, tasting or market outing if arranged. Keep a relaxed evening to check the Bukhara connection.
        Take the confirmed connection to Bukhara and settle near the old town. Walk to Lyabi-Hauz if arrival leaves daylight.
        Explore the trading domes and neighboring squares in daylight. Choose a local lunch between visits.
        Visit a second publicly accessible Bukhara site. Keep a separate time for a market or a tasting you have booked.
        Choose a quiet Bukhara walk and a longer meal before the return. Check the onward connections and overnight route.
        Start the return toward the Fergana Valley with reserved transport and time between stages. Avoid fixed arrival commitments.
        Continue east on the verified routing and leave a buffer for rail or road changes. Keep your accommodation updated.
        Finish the return toward Kokand and settle near the confirmed gateway route. Use the evening to pack and check departure details.
        Leave from the approved gateway with time for the transfer and check-in. Keep a return alternative if service changes.
    """),
    "CN1": days("""
        Arrive in Beijing and settle near transport. Confirm your Forbidden City entry arrangements over an easy first meal.
        Give the Forbidden City its own morning and follow the confirmed route through the main courtyards. Keep the afternoon light.
        Return to central Beijing for a public neighborhood walk or a separate open museum. Leave a good lunch and rest block.
        Spend the day at the Mutianyu Great Wall using a confirmed pickup and visitor entrance. Choose a walking distance that suits the group.
        Visit the Temple of Heaven and explore the surrounding park paths if open. Keep the evening free for your final Beijing meal.
        Take the transfer to Beijing Capital with a buffer for city travel and check-in. Collect bags before leaving the hotel area.
    """),
    "CN2": days("""
        Arrive in Shanghai and settle near the city transport network. Walk the Bund waterfront if time allows and look across toward Pudong.
        Visit Yu Garden and spend a separate block in the surrounding old-city streets. Stop for lunch before heading to your next neighborhood.
        Take the planned Hangzhou connection for West Lake. Choose a walkable stretch of shoreline and leave enough time for the Shanghai return.
        Keep breakfast close to the hotel and reach Hongqiao early. Check which station or terminal entrance your departure uses.
    """),
    "CN3": days("""
        Reach Chengdu and check into a base with easy local transport. Confirm the Panda Base entrance and time for the morning.
        Give the Panda Base an early visit when your entry allows. Walk the public paths and keep a generous lunch break.
        Spend a second Chengdu day on a neighborhood and a local meal. Set aside time to verify the pickup or station for Leshan.
        Travel to Leshan and choose a public Giant Buddha viewpoint or visitor route. Allow time for queues and the walk to the arranged return.
        Keep a reserve for Leshan weather or make it a lower-key Chengdu food day. Reconfirm the Xi’an connection before packing.
        Take the reserved intercity connection to Xi’an. Check in and locate a few streets to explore without crossing town.
        Give central Xi’an a heritage walk and a sit-down meal. Keep time for a market or a separate museum if open.
        Spend a full morning at the Terracotta Army site, allowing time between exhibition halls. Confirm the return ride before entering.
        Start the return toward Chengdu and stay near a dependable gateway connection. Leave any extra Xi’an visit flexible.
        Reach the chosen Chengdu terminal with time for baggage and check-in. Verify transport before leaving the accommodation.
    """),
    "CN4": days("""
        Reach Guilin and settle near your planned transport. Keep the first stroll close to the lodging and find an easy place to eat.
        Take a walk along an accessible Guilin riverside area. Give the city views their own time before choosing lunch.
        Choose a second Guilin viewpoint or a sheltered alternative if visibility is poor. Confirm how your luggage will reach Yangshuo.
        Travel to Yangshuo on the confirmed connection and settle into your base. Use the afternoon for an easy orientation by the river.
        Choose a short public countryside outing near Yangshuo. Check the safe return route before setting out and allow time for a meal.
        Give a second view of the karst landscape its own visit. Keep an accessible land alternative if a river option is unsuitable.
        Use a slower Yangshuo morning as a weather reserve or town walk. Confirm the rail or road stages toward Zhangjiajie.
        Begin the longer transfer to Zhangjiajie, with time between connections. Reserve only a nearby meal after check-in.
        Visit an open Zhangjiajie National Forest Park area and give the internal transfers a proper buffer. Choose a manageable walking loop.
        Explore a different park sector if open or revisit a viewpoint in better weather. Confirm how the internal transport returns to your gate.
        Use a second park reserve or a shorter town outing. Verify the departure and accommodation arrangements for the return to Guilin.
        Travel back toward the Guilin gateway on the confirmed route. Keep the hotel check-in and last meal flexible.
        Allow time for the final Guilin terminal transfer and check-in. Leave the last day free of separate park plans.
    """),
    "CN5": days("""
        Arrive in Kashgar and settle near the Old Town or your chosen transport. Confirm the route and any current access requirements.
        Walk public streets in Kashgar’s Old Town and stop for a sit-down meal. Leave time to see a different area later.
        Choose a public craft or market outing. Confirm opening days before arriving and ask before photographing people in workplaces.
        Keep a slower Kashgar day for a second neighborhood or delayed activity. Check the first eastbound transport and overnight.
        Begin the journey toward Turpan using the confirmed route. Allow a separate day for the longer transport stage.
        Continue toward Turpan as needed and check into the next base. Keep dinner and local shopping close to the accommodation.
        Choose one open Turpan heritage site and leave time for road travel from town. Use shade and a separate lunch block.
        Give a second Turpan outing its own morning. Check access and the return pickup before choosing a departure time.
        Spend a short day close to town or move an earlier visit to this block. Confirm transport toward Dunhuang.
        Take the verified connection toward Dunhuang and allow for transfers. Keep the afternoon easy if arrival runs late.
        Choose a booked Dunhuang heritage visit if available, checking which entry and transport are included. Keep a less demanding alternative.
        Plan a separate landscape or city outing in daylight. Take time for a meal and focus on one accessible site.
        Keep a Dunhuang reserve day for a delayed heritage booking or a final short walk. Reconfirm the westbound return.
        Start the long return toward Kashgar with the route and intermediate stay confirmed. Leave any optional stops flexible.
        Finish positioning near the gateway and set out luggage for departure. Use the day to absorb any delayed connections.
        Reach the Kashgar airport with time for the final transfer and baggage. Keep the last morning close to the base.
    """),
    "CN6": days("""
        Arrive through the catalog’s Xi’an gateway and settle into your first base. Confirm the long circuit and reserved transfers.
        Start with a walk in central Xi’an and a local meal. Choose one heritage area to explore at a comfortable pace.
        Give a second Xi’an heritage outing its own time. Use the afternoon for a market walk or an easy rest near the stay.
        Keep a flexible Xi’an day for a museum or a delayed visit. Prepare for the confirmed Chengdu connection.
        Travel to Chengdu and settle near useful transport. Plan a short evening outing and confirm your first local visit.
        Choose a Chengdu neighborhood and a public park or heritage area. Take time to stop for tea before lunch.
        Give a food outing or market block its own day. Ask about spice levels and choose a meal the group can share.
        Select an optional confirmed visit around Chengdu or make this a closure reserve. Check the approach to Lijiang before packing.
        Begin the journey to Lijiang with enough time for connections and baggage. Keep check-in flexible if the travel stages run long.
        Settle near Lijiang’s old town and make a short orientation walk. Confirm an accessible route if your group prefers fewer steps.
        Walk public old-town lanes with time for a market or courtyard visit. Pause for lunch instead of covering the whole area at once.
        Give Black Dragon Pool or a similar accessible local visit its own block. Choose a viewpoint based on weather and current access.
        Use a second Lijiang day for a slower walk or an approved area outing. Keep an easy land option if conditions change.
        Reserve part of the day for rain or a missed visit. Check the Shanghai transfer, baggage and next hotel before evening.
        Take the confirmed onward connection to Shanghai. Keep any evening outing close to the accommodation.
        Walk the Bund and spend time comparing views on either side of the river. Leave an unhurried break for food.
        Choose a Shanghai garden or heritage neighborhood. Use a separate afternoon block for shopping or a quiet meal if desired.
        Spend a second city day in a different district and keep transport simple. Confirm the return to Xi’an once back at the hotel.
        Start the return toward Xi’an using the verified connection. Allow overnight time if needed between travel stages.
        Position near the Xi’an gateway and finish packing. Keep this day available for delayed rail or road connections.
        Reach the selected Xi’an terminal with the required check-in buffer. Leave the last morning open around luggage and transport.
    """),
    "EG1": days("""
        Arrive through Sphinx and settle within reach of the planned sites. Check which Giza gate your driver will use.
        Give the pyramids and plateau a full morning with time between viewpoints. Confirm the gate ticket and any optional interior entry separately.
        Spend a focused block at the Grand Egyptian Museum after checking current gallery access. Choose a few collections and leave room for a break.
        Walk the lanes around Khan el-Khalili and stop for a meal or tea. Choose a known pickup point outside the busiest lanes.
        Return to Sphinx with a road and terminal buffer. Keep last errands close to the accommodation.
    """),
    "EG2": days("""
        Reach Luxor and confirm cruise embarkation and the first hotel or cabin. Keep an easy first meal close to the base.
        Choose a major Luxor temple visit on the confirmed itinerary. Allow time between courtyards and take a break in shade.
        Give a second Luxor-area heritage visit its own morning. Check the crew’s boarding instructions before setting out.
        Use the river travel block for rest and listening to the cruise briefing. Confirm which excursions your selected sailing covers.
        Visit Edfu subject to the actual sailing and site schedule. Agree the shore pickup point and return time with the crew.
        Reach Aswan and choose one easy public walk or a Nile-side meal after settling in. Keep other plans flexible.
        Visit Philae if on your confirmed plan and check the boat arrangement and entry separately. Prepare the return to Luxor afterward.
        Use the verified Luxor return and keep a generous terminal buffer. Arrange an extra overnight in advance if the timings require it.
    """),
    "EG3": days("""
        Arrive in Cairo and spend your first available block at Khan el-Khalili. Compare stalls before choosing a tasting, purchase or tea stop.
        Give Zamalek a separate morning around two walkable food stops. Leave time for a sit-down lunch and easy transport back.
        Take the confirmed day trip to Alexandria and choose one seafood meal and a short waterfront stretch. Keep enough time for the Cairo return.
        Keep the final morning near the accommodation and pick up any last food purchases before the Cairo terminal transfer.
    """),
    "EG4": days("""
        Reach Sharm el-Sheikh and check in with the operator. Keep time to review equipment, access and the upcoming road legs.
        Travel toward Dahab and take a short waterfront walk after settling in. Confirm tomorrow’s activity meeting point.
        Meet the certified water operator and choose a suitable outing based on conditions and group experience. Keep an alternative on land.
        Give Dahab a day for a longer waterfront walk, a meal and rest. Check the mountain approach with the driver.
        Transfer to the agreed Mount Sinai base and review the current access and guide arrangements. Keep the evening clear.
        Take only the approved guided route if conditions suit. Use a shorter outing if the full plan is unsuitable.
        Keep a mountain-weather reserve or start the return toward the coast. Confirm the Ras Mohammed operator and pickup before evening.
        Visit Ras Mohammed through the confirmed site access with an approved operator as required. Keep an accessible land alternative in mind.
        Use the second marine block only if conditions and the operator’s schedule allow it. Spend the rest of the day at an easy pace.
        Keep the required rest and travel interval with the operator. Reposition near the Sharm gateway without adding a water activity.
        Transfer to the Sharm terminal with a baggage and check-in buffer. Keep the last morning clear of excursions.
    """),
    "EG5": days("""
        Arrive through Sphinx and settle on the appropriate side of the city. Confirm vehicles, water and overnight stops with your operator.
        Drive toward Bahariya and leave the rest of the day for settling in. Ask about nearby public areas that suit a short walk.
        Take a Bahariya oasis outing and give the local landscape time. Keep a separate supplies and lunch stop before returning.
        Keep a Bahariya reserve for road and weather changes. Confirm the permitted White Desert access and camping arrangements.
        Enter the approved White Desert route with the operator and stop at designated viewpoints. Check the facilities and supplies before settling.
        Explore additional formations from the permitted route if conditions allow. Give the afternoon to rest or a short second outing.
        Start the desert exit and confirm the long approach toward Siwa. Use an intermediate stay if required by the route.
        Continue to Siwa and settle near your planned visits. Keep the evening close to your lodging after the road.
        Choose a public heritage visit in Siwa and use the cooler part of the day for walking. Add a long lunch break.
        Give the oasis a second accessible outing or use it as a rest day. Confirm the onward vehicle and daylight departure.
        Reserve time for weather or a missed Siwa visit. Prepare for the longer road journey toward Alexandria.
        Travel toward Alexandria and check in when the road allows. Keep the evening meal near your hotel.
        Take an Alexandria waterfront walk and a separate lunch. Choose one nearby heritage stop if time and access permit.
        Use the verified road transfer back toward the Sphinx gateway. Stay near the terminal route and keep dinner easy.
        Leave for Sphinx with a full road and terminal buffer. Keep the final morning available if the previous drive was delayed.
    """),
    "EG6": days("""
        Reach Borg El Arab and settle in Alexandria. Keep the evening free after picking up luggage and arranging city transport.
        Explore a public stretch of the Alexandria waterfront and pause for a seafood meal. Use a short return walk near the hotel.
        Choose a separate Alexandria heritage visit and verify opening and transport. Keep a second shorter visit optional.
        Use the city buffer for a quieter neighborhood or an activity you missed. Confirm the onward transport to Luxor.
        Begin the verified journey south toward Luxor, keeping time for any intermediate change or overnight.
        Continue to Luxor and settle within reach of your planned temple visits. Keep a short neighborhood walk optional after arrival.
        Give a major Luxor temple an unhurried visit and plan a shaded break. Compare separate entry options in advance.
        Choose a West Bank heritage outing with pickup and return confirmed. Keep a manageable number of sites for one day.
        Use a second Luxor day for a different temple or a local meal and easy walk. Leave room for closures or heat.
        Keep a flexible day for a delayed Luxor visit and prepare the booked onward journey to Aswan.
        Transfer to Aswan and settle near the river or your planned pickup. Give the rest of the day to a short orientation.
        Spend a morning on the Philae visit if booked, with boat and admission details confirmed. Rest near your base afterward.
        Give a separate Aswan riverfront or heritage outing time. Use lunch to check the long Abu Simbel transport arrangements.
        Keep a day for a local market, an open museum or weather. Reconfirm the exact pickup and departure for Abu Simbel.
        Begin the arranged Abu Simbel journey and leave plenty of time for road travel. Settle before planning a second nearby outing.
        Visit the public route through the Abu Simbel temples. Take time to compare the two monuments and follow current access instructions.
        Use the reserve to cover changed access and start the return toward Aswan as arranged. Keep the afternoon free for the road.
        Continue north along the verified return route. Leave enough time between transport and the planned overnight.
        Complete another return stage toward Alexandria or use the time for a delayed connection. Keep accommodation check-in flexible.
        Settle within reach of Borg El Arab and prepare for the terminal transfer. Use any spare block for a local meal.
        Depart from Borg El Arab with space for road travel and check-in. Keep the day clear of longer Alexandria outings.
    """),
}
