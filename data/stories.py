from hashlib import md5
from pathlib import Path
from urllib.parse import quote

from data.package_photos import PACKAGE_PHOTOS, PHOTO_LOCATIONS, SITE_PHOTOS


COUNTRY_COVERS = {
    "Pakistan": "PK1", "Saudi Arabia": "SA3", "Maldives": "MV1", "Japan": "JP2",
    "Iran": "IR1", "Turkey": "TR1", "Mongolia": "MN3", "Uzbekistan": "UZ2",
    "China": "CN1", "Egypt": "EG1",
}


def photo_urls(filename):
    normalized = filename.replace(" ", "_")
    encoded = quote(normalized)
    bucket = md5(normalized.encode(), usedforsecurity=False).hexdigest()
    base = f"https://upload.wikimedia.org/wikipedia/commons"
    return (f"{base}/thumb/{bucket[0]}/{bucket[:2]}/{encoded}/1280px-{encoded}",
            f"{base}/{bucket[0]}/{bucket[:2]}/{encoded}")


PHOTOS = {}
photo_dir = Path(__file__).resolve().parents[1] / "public" / "assets" / "photos"
for place, (slug, filename, author, license_id, alt) in (PACKAGE_PHOTOS | SITE_PHOTOS).items():
    if license_id == "cc0":
        label = "CC0 1.0"
        license_url = "https://creativecommons.org/publicdomain/zero/1.0/"
    elif license_id == "public-domain":
        label = "Public domain"
        license_url = "https://creativecommons.org/publicdomain/mark/1.0/"
    else:
        mode, version, *region = license_id.split("/")
        label = f"CC {mode.upper()} {version}" + (" Poland" if region else "")
        license_url = f"https://creativecommons.org/licenses/{license_id}/"
    local = photo_dir / f"{slug}.jpg"
    changes = ("Resized and compressed web copy. Display crop varies by screen." if local.is_file()
               else "Wikimedia thumbnail. Display crop varies by screen.")
    PHOTOS[place] = {
        "url": f"/assets/photos/{local.name}" if local.is_file() else photo_urls(filename)[0],
        "source": "https://commons.wikimedia.org/wiki/File:" + quote(filename.replace(" ", "_")),
        "author": author, "license": label, "license_url": license_url, "alt": alt,
        "changes": changes, "location": PHOTO_LOCATIONS[place],
    }
for country, key in COUNTRY_COVERS.items():
    PHOTOS[country] = PHOTOS[key]


STORY_TEXT = {
    "1": [
        "The best decision in a seven-day Hunza plan is to leave one day blank. Treat the Karakoram Highway as part of the trip. Before you leave, ask the driver where you can stop for a meal, which stretches are easier in daylight, and whether the guesthouse can hold your room if you arrive late.",
        "Use the arrival day to buy drinking water, charge your phone and pick up something for breakfast. Save the address and a nearby landmark offline. A short walk and an early dinner are plenty after a long road day, especially if the approach to the guesthouse is steeper than it looks on a map.",
        "Give Karimabad its own morning. Start with Baltit Fort and take time to look across the valley before walking back through the lanes. A bakery or tea stop gives the group a natural place to pause. Keep any second fort or village visit for another block, so you can linger at the first.",
        "Put Attabad Lake and Passu together on a separate outing. Ask your driver to pick a safe lakeside stop and a suitable viewpoint for the Passu Cones. If you want a boat ride, agree on the landing point, the price and the return pickup before boarding. A shoreline visit still gives the lake plenty of time.",
        "Choose the season around what you most want to see. Spring and autumn suggest very different landscapes, and conditions can change within either season. Ask about the specific road you will use and the forecast for your overnight base. Confirm whether the room has heat and where you will eat if you arrive after dark.",
        "Pack for the evening you will actually spend outside. A warm layer, a windproof jacket and shoes with grip take priority. Put them where you can reach them in the car, along with water and a small snack. Keep chargers and a backup power bank in the same pouch so you can find everything at the next stop.",
        "The spare day is where the trip gets easier. If the highway ran late, move the lakeside visit there. If the weather closed in at Passu, give the viewpoint another chance. If the plan worked, take a longer breakfast and a village walk, then return to Gilgit with room for the last connection.",
    ],
    "2": [
        "Three friends can build a short Uzbekistan trip around two guesthouses and a train. Use Samarkand for the first two nights and Bukhara for the second half. Check the rail date before paying for a room, especially for weekends. The cheaper room can lose its advantage when every outing needs a separate ride.",
        "Day one goes to the Registan and a bazaar lunch. Give the square time before adding a second admission. Decide which interiors each friend wants to see, then agree where to meet if you split up. On the budget sheet, count the room share, one main admission, food and the station pickup if you used one.",
        "On day two, choose one more landmark, such as the Bibi-Khanym area or Shah-i-Zinda, and spend time walking between stops. Put each ticket on its own line, even if the group buys them together. One paid visit and one long walk make it easier to stay within the day’s allowance.",
        "Day three is the rail day. Check the station name on the confirmation and leave room for getting to and from both terminals. Budget one ticket per traveler and split the station rides only among people who take them. After checking in, find an easy meal near Lyabi-Hauz and save time for a stroll.",
        "For day four, start from Lyabi-Hauz and walk between the old squares and trading domes. Pick one paid interior or guided visit and use the rest of the morning to wander. Set aside money for lunch before considering ceramics or textiles. Purchases belong on a personal line so the group meal fund stays easy to track.",
        "For the spending sheet, give each day columns for room share, food, admissions and local transport. Keep the intercity fare on its own row. Divide the room’s full price, including any fees, by the number of people staying. Everyone can then add their own admissions and purchases without redoing the shared calculation.",
        "Use the current quoted room, ticket and ride prices when you fill in the sheet. Confirm whether breakfast comes with the room, keep screenshots of paid reservations and carry a small reserve for a changed train or an extra taxi. Settle the shared expenses each evening while everyone remembers who paid.",
    ],
    "3": [
        "Begin in Sultanahmet while you have energy for the big sights. Pick the interior you care most about and check its visitor hours before you leave the hotel. A few minutes around the square can help you get your bearings, and an easy lunch nearby is enough of a second plan for the morning.",
        "Leave the afternoon for a walk and a simit. Find a place to sit, note where you can refill water or top up transit and save the route back to your room. If you want to walk into the bazaar, pick a recognizable gate for leaving. It is easy to spend more time there than the map suggests.",
        "Give the ferry its own morning. The public operator lists services between Kadıköy, Karaköy and Eminönü. Check the landing on both sides and make a note of a return service that suits you. Bring a light layer for the deck and keep time for breakfast after you cross.",
        "On the other shore, choose a few breakfast dishes together and order from a menu with prices. If the waterfront is busy, walk a street or two inland before choosing a table. Leave the rest of the morning open for small shops, a second glass of tea or a slow walk back to the pier.",
        "On the third day, start around Galata and walk downhill toward Karaköy. Work out whether you want to take the same slope back before you reach the water. Think about shoes and steep stretches when the group has different walking speeds. A café near the end of the route makes a reliable meeting place.",
        "A missing charger costs less time if your room address, next ferry pier and nearest transit stop are saved offline or written down. Keep the address as the accommodation provides it, so you can show it to someone who offers directions. Charge the backup battery when you return for the evening.",
        "Keep the fourth day for a closed sight, a canceled ferry or the neighborhood you liked most. If the city gave you four clear mornings, give that last one to a long breakfast and a walk near your base. Allow a separate block for collecting bags and the final cross-city transfer.",
    ],
    "4": [
        "A local-island guesthouse is a good starting point when you want more time in the water. Compare Maafushi and Dhigurah by the crossing, what the room includes and how far you will walk with wet gear. Ask the host where you will meet your boat and what happens if you arrive after the last practical connection.",
        "Give the first afternoon to the island. Find the designated beach, the village walking routes and a place to dry equipment. Ask the host which shore areas suit your swimming ability. If the day is windy, turn the outing into a walk and a meal while the operator checks the next morning.",
        "Ask exactly what a reef outing covers. Confirm the boat, guide, flotation equipment and mask rental and whether there are extra charges for permits, equipment or a different pickup. If someone in the group is new to snorkeling, tell the operator in advance and choose a trip that suits their confidence and experience.",
        "Give wildlife room and follow the crew’s directions in the water. If a turtle or reef shark appears, watch from the distance the guide sets and keep clear of coral. Sightings vary. A shorter outing with suitable conditions can still leave plenty to see without building the budget around any one animal.",
        "When the sea is rough, the best backup is an island day you already want to do. Walk the village, try a local lunch and leave time for the operator to offer another slot. Confirm how cancellations and rescheduling work before paying, especially when the last available morning is also a transfer day.",
        "Write the guesthouse, island transfers, meals and reef trip as separate budget lines. Check whether taxes and breakfast are part of the stay quote. Compare the full island cost with a bundled resort quote over the same nights, and include any transfers or equipment you would pay for under either option.",
        "Give the final departure its own plan. Confirm the pier, luggage allowance and return ride, and follow the dive operator’s required interval before onward travel if you booked a dive. A night near the gateway can make the departure simpler when the island crossing and the last connection are on separate bookings.",
    ],
    "5": [
        "Keep Kyoto to two sights a day and pick them in the same part of the city. Start one morning around Fushimi Inari. Decide how far uphill you want to walk before you enter the gates, and tell the group where you will turn back. Leave a longer lunch break than the map suggests.",
        "After the shrine area, keep the next stop within reach of the same transit corridor. A short walk and a meal can be a satisfying second plan. Check different sites’ hours individually. Look at the walk from the station as well as the time displayed for the train or bus.",
        "Give Arashiyama a separate morning. Pair the bamboo path with the river, and choose one nearby place to eat before you cross town. If the path is crowded, keep going only where public access is clear or spend more time nearer the river. The point of the spare time is to choose as you go.",
        "On a Higashiyama day, allow time for the slopes and lanes below Kiyomizu-dera. Take enough time to make the climb at the group’s pace. Pause in a public space for photos and keep temple entrances and residential lanes clear while you are finding your way.",
        "Build a rain version before deciding what you need to book. Move the exposed walks and keep a garden, smaller heritage stop or long meal in the plan where it still makes sense. If a site has steps, ask the visitor service about access before choosing it as the alternative.",
        "The foliage changes across the city and from week to week. Choose places that appeal even when the color is different from the pictures. Bring shoes you want to walk in all day, a light layer for an early start and a plan for keeping bags dry if the afternoon turns wet.",
        "Leave the last afternoon open. Return to a neighborhood you enjoyed, take more time over lunch or use the block for a walk missed earlier in the trip. Give luggage collection and the next train their own time so the final morning can stay as slow as the first.",
    ],
    "6": [
        "Set up the first Cairo day around one neighborhood. Look at where the metro puts you and work out how you will travel from the station to your actual destination. Save the written address of the accommodation and a nearby landmark so a phone battery or a missed turn is easier to deal with.",
        "Give Khan el-Khalili a block long enough to wander. Choose an easy entrance and tell everyone where you will meet if the group splits. Walk a few lanes, then sit for tea or lunch before you go back. A break gives you time to think about what you have seen and what you might want to buy.",
        "For a purchase, compare two shops before bargaining. Ask about the material, the size and whether the price covers the whole item. Decide what it is worth to you, then make an offer you would be happy to pay. If you would prefer to keep looking, saying thanks and moving on is also fine.",
        "Keep small daily expenses in a separate budget from admissions. Add the rides between districts, the ride back after dinner, sit-down meals, drinks and anything you expect to buy. That gives each person an idea of their own spending before the first market visit.",
        "Put the Giza Plateau on a separate morning. Check the official ticket information, agree on the entrance and ask how an optional interior visit works. Give the outdoor site extra time for walking between viewpoints and keep a water and shade break in the plan.",
        "Some public streets on the Giza side may give a distant view when visibility is good. Use it as a bonus on a route you are already taking. Plan on a plateau ticket if you want to walk between the monuments and treat a separate interior visit as its own decision.",
        "Save enough of the afternoon for a sit-down meal and the transfer back. Pick a familiar drop-off point near the accommodation and check that everyone has the address. Heat, traffic and an unexpected queue are easier to absorb when there is time left before dinner.",
    ],
}

STORY_RESOURCES = {
    "1": ("Gilgit-Baltistan tourism guide to Hunza", "https://www.visitgilgitbaltistan.gov.pk/district/id/8"),
    "2": ("Uzbekistan Railways ticket information", "https://railway.uz/en/interaktivnye_uslugi/chasto_zadavaemye_voprosy/"),
    "3": ("Şehir Hatları ferry timetables", "https://sehirhatlari.istanbul/en/seferler"),
    "4": ("Dhigurah Island Council", "https://dhigurah.gov.mv/en/about"),
    "5": ("Kyoto’s official guide to Kiyomizu and Arashiyama", "https://kyoto.travel/en/travel-inspiration/things-to-keep-in-mind-while-exploring-kyoto-and-its-kiyomizu-arashiyama-and-gion-areas/"),
    "6": ("Egypt’s Ministry of Tourism and Antiquities guide to Giza", "https://egymonuments.gov.eg/archaeological-sites/giza-plateau"),
}
