from hashlib import md5
from pathlib import Path
from urllib.parse import quote


PHOTO_FILES = {
    "Pakistan": ("pakistan", "Attabad lake, Hunza Valley, Pakistan.jpg", "Zawar sheikh", "by-sa/4.0",
                 "Turquoise Attabad Lake between steep mountains in Hunza"),
    "Saudi Arabia": ("saudi-arabia", "Qasr al-Farid.jpg", "Radosław Botev", "by/3.0/pl",
                     "The carved Qasr al-Farid tomb at Hegra"),
    "Maldives": ("maldives", "Maafushi-Beach-Maldives.jpg", "Nicolai Edgar Andersen", "by-sa/4.0",
                 "The beach and blue water at Maafushi"),
    "Japan": ("japan", "Kiyomizudera autumn.jpg", "lumoplank", "cc0",
              "Kyoto’s Kiyomizu-dera in autumn foliage"),
    "Iran": ("iran", "Naqsh-e Jahan Square, Isfahan.jpg", "Erfan Ghofrani", "by-sa/4.0",
             "Naqsh-e Jahan Square in Isfahan"),
    "Turkey": ("turkey", "View of Bosphorus from the Galata Tower.jpg", "Yair Haklai", "by-sa/4.0",
               "Boats and neighborhoods along the Bosphorus in Istanbul"),
    "Cappadocia": ("cappadocia", "Hot air balloons over Goreme.jpg", "Alejandro Mantecon Guillén", "by-sa/4.0",
                   "Hot air balloons above rock formations in Göreme"),
    "Mongolia": ("mongolia", "Khongoryn Els sand dunes.jpg", "Zoharby", "by-sa/3.0",
                 "Sand dunes at Khongoryn Els in the Gobi"),
    "Uzbekistan": ("uzbekistan", "RegistanSquare Samarkand.jpg", "Gustavo Jeronimo", "by/2.0",
                   "The tiled madrasas of the Registan in Samarkand"),
    "China": ("china", "Great Wall of China at Mutianyu.JPG", "CTLiotta", "cc0",
              "The Great Wall winding along the wooded hills at Mutianyu"),
    "Egypt": ("egypt", "Great Pyramid of Giza panorama.jpg", "kallerna", "by-sa/3.0",
              "The Great Pyramid of Giza and the surrounding plateau"),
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
for place, (slug, filename, author, license_id, alt) in PHOTO_FILES.items():
    if license_id == "cc0":
        label = "CC0 1.0"
        license_url = "https://creativecommons.org/publicdomain/zero/1.0/"
    else:
        mode, version, *region = license_id.split("/")
        label = f"CC {mode.upper()} {version}" + (" Poland" if region else "")
        license_url = f"https://creativecommons.org/licenses/{license_id}/"
    local = photo_dir / f"{slug}.jpg"
    PHOTOS[place] = {
        "url": f"/assets/photos/{local.name}" if local.is_file() else photo_urls(filename)[0],
        "source": "https://commons.wikimedia.org/wiki/File:" + quote(filename.replace(" ", "_")),
        "author": author, "license": label, "license_url": license_url, "alt": alt,
    }


STORY_TEXT = {
    "1": [
        "The best decision in a seven-day Hunza plan is to leave one day blank. Treat the Karakoram Highway as part of the trip. A long road day is easier with daylight, water, a charged phone and a flexible check-in.",
        "Use Karimabad as a base for the first few nights. Spend the first morning on foot around the village and Baltit Fort. Pair Attabad Lake and Passu on a separate day, with a safe roadside viewpoint picked before the drive.",
        "Pack for the evening you will actually spend outside. Layers, a windproof jacket and shoes with good grip are more useful than a second outfit. Spring and autumn can both offer different views, but check recent road and weather reports before choosing a date.",
        "If the road day runs late, move the lakeside visit to the spare day. If it does not, that day is yours for a slow breakfast and a last look at the valley.",
    ],
    "2": [
        "Three friends can build a small Uzbekistan trip around two bases. Start in Samarkand and end in Bukhara, using the rail connection between them. Look up the train before booking the guesthouse, especially for a weekend.",
        "Day one is for the Registan, a bazaar lunch and an early evening. Day two leaves time for a second big sight and the quieter streets in between. Put admission and meals in separate lines on your budget so you can see which choices are flexible.",
        "Day three is the rail day. Split the guesthouse room among three, keep each train ticket as a per-person expense and set aside a transfer allowance at both ends. On day four, start from Lyabi-Hauz and walk between the historic squares.",
        "For a spending sheet, give each day a row and four columns: room share, food, admissions and local transport. Keep the intercity fare on its own row. Use current prices from the operator and the accommodation when you fill in the amounts.",
    ],
    "3": [
        "Begin in Sultanahmet while you have energy for the big sights. Leave the afternoon for a walk and a simit, then make a note of where you can refill water and top up transit.",
        "Give the ferry its own morning. Bring a light layer for the deck and check the return service before boarding. A simple route with one crossing leaves time to sit down for breakfast on the other shore.",
        "On the third day, start around Galata and walk downhill toward the water. A lost charger costs less time if your map, accommodation address and next ferry stop are written down.",
        "Keep the fourth day for the stop you missed. Istanbul rewards spare time between neighborhoods more than another landmark squeezed into the afternoon.",
    ],
    "4": [
        "A local-island guesthouse is a good starting point if your priority is time in the water. Compare Maafushi or Dhigurah by transfer times, whether breakfast is included and how far you will need to carry your gear.",
        "Ask the operator exactly what a reef outing covers. Verify the boat, guide, life jacket and mask rental, then ask what happens if the sea turns rough. Keep the request small enough that you can shift it to another day.",
        "Leave one free swim day. Ask where swimming is permitted, pay attention to current and follow a guide’s instructions. Give turtles and reef sharks room and avoid touching the coral.",
        "Write the guesthouse, island transfer and reef trip as separate budget items. That makes it easier to compare a local stay with a bundled resort price.",
    ],
    "5": [
        "Keep the Kyoto plan to two sights a day. Start one morning around Fushimi Inari and decide how far up the hillside you want to walk before you start climbing. Check each site's opening hours separately.",
        "Give the next morning to Arashiyama. There is room for the bamboo path and the river without crossing town at lunch. Spend an afternoon somewhere you can stay after the planned stops are done.",
        "On a Higashiyama day, build in time for the slopes and lanes below Kiyomizu-dera. Peak foliage moves with the season, so choose places you want to see with or without the color.",
        "The slow plan is also the flexible plan. If rain changes the first morning, a spare afternoon makes it much easier to move a walk to another day.",
    ],
    "6": [
        "Set up the first Cairo day around one neighborhood. Use the metro for the longer city legs and decide how you will continue from the station. Keep the written address of your accommodation with you.",
        "Give Khan el-Khalili time to wander. If you want to buy something, ask the price and compare two shops before bargaining. A fair figure depends on the item, its quality and your budget, so make your decision before the conversation gets rushed.",
        "Put the Giza Plateau on a separate morning. Ask what the gate ticket covers and what costs extra. Nearby streets can give you a distant glimpse, while access to the plateau and interior visits have separate rules.",
        "Save enough time for a sit-down meal and the transfer back. Heat, traffic and an extra queue are easier to handle when the afternoon still has room.",
    ],
}
