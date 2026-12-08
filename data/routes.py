from decimal import Decimal
from urllib.parse import urlencode

from data.daily_plans import DAILY_PLANS
from data.japan_itineraries import JAPAN_EVIDENCE, JAPAN_ITINERARIES
from data.maldives_itineraries import MALDIVES_EVIDENCE, MALDIVES_ITINERARIES
from data.package_planning import PACKAGE_PLANNING
from data.pakistan_itineraries import PAKISTAN_EVIDENCE, PAKISTAN_ITINERARIES
from data.route_legs import RESEARCHED_LEG_NOTES, ROUTE_LEGS
from data.saudi_itineraries import SAUDI_EVIDENCE, SAUDI_ITINERARIES
from settings import USD_TO_PKR


# Approximate map points for the catalog's route order. Broad destination names
# use a representative settlement, trailhead or visitor entrance.
PLACES = {
    "Pakistan": """
GIL|35.919|74.334
Chilas|35.420|74.096
Karimabad|36.321|74.669
Attabad Lake|36.329|74.867
Passu|36.469|74.906
LHE|31.522|74.403
Walled City|31.585|74.317
Badshahi Mosque|31.588|74.310
Lahore Fort|31.588|74.315
Food Street|31.586|74.311
KDU|35.335|75.536
Skardu|35.298|75.635
Shangrila Lake|35.426|75.455
Deosai Plains|35.001|75.478
Shigar Fort|35.428|75.738
PEW|33.994|71.514
Swat|34.775|72.362
Kalam|35.479|72.585
Chitral|35.851|71.787
Kalash Valleys|35.684|71.637
ISB|33.550|72.826
Taxila|33.746|72.793
Lahore|31.554|74.343
Multan|30.197|71.469
Mohenjo-daro|27.329|68.138
Askole|35.682|75.817
Concordia|35.741|76.514
K2 Base Camp|35.830|76.514
""",
    "Saudi Arabia": """
JED|21.671|39.157
Makkah|21.422|39.826
Madinah|24.468|39.611
Jeddah Al-Balad|21.483|39.187
Al-Balad|21.483|39.187
Corniche|21.595|39.106
Seafood Souk|21.481|39.169
ULH|26.480|38.128
AlUla|26.608|37.924
Hegra|26.789|37.952
Elephant Rock|26.688|37.973
Dadan|26.664|37.912
RUH|24.957|46.699
Diriyah|24.735|46.573
National Museum|24.647|46.710
Edge of the World|24.941|45.992
AHB|18.240|42.656
Abha|18.216|42.505
Rijal Alma|18.211|42.278
Jazan|16.889|42.551
Farasan Islands|16.702|42.116
MED|24.553|39.705
Riyadh|24.713|46.675
Al-Ahsa Oasis|25.397|49.567
""",
    "Maldives": """
MLE|4.192|73.528
Malé|4.175|73.509
Maafushi|3.941|73.490
Guraidhoo|3.901|73.467
Dhigurah|3.530|72.930
Ari Atoll Reef|3.548|72.923
North Malé Atoll|4.334|73.534
Baa Atoll|5.156|73.130
Hanifaru Bay|5.176|73.149
Utheemu|6.836|73.116
Addu City|−0.600|73.083
GAN|−0.693|73.155
Fuvahmulah|−0.298|73.424
Thulusdhoo|4.373|73.653
""",
    "Japan": """
HND|35.549|139.780
Asakusa|35.715|139.796
Shibuya|35.659|139.700
Tsukiji Outer Market|35.665|139.770
Akihabara|35.699|139.772
ITM|34.785|135.438
Nara|34.689|135.840
Fushimi Inari|34.968|135.772
Kinkaku-ji|35.039|135.729
Arashiyama|35.017|135.672
Hakone|35.233|139.107
Kyoto|35.011|135.768
Osaka|34.687|135.526
MMJ|36.166|137.923
Matsumoto|36.238|137.972
Kamikochi|36.249|137.639
Takayama|36.146|137.252
Shirakawa-go|36.257|136.906
OKD|43.117|141.381
Sapporo|43.062|141.354
Otaru|43.191|140.994
Shiretoko|44.122|145.080
Hiroshima|34.392|132.453
Beppu|33.317|131.469
Tokyo|35.681|139.767
""",
    "Iran": """
IFN|32.751|51.862
Isfahan|32.657|51.677
Shiraz|29.610|52.532
Persepolis|29.935|52.891
THR|35.690|51.313
Grand Bazaar|35.674|51.422
Golestan Palace|35.680|51.420
Tajrish|35.805|51.429
KKS|33.895|51.577
Kashan|33.985|51.410
Yazd|31.897|54.357
Meybod|32.248|54.016
Damavand|35.952|52.110
Alam-Kuh|36.375|50.961
Masuleh|37.155|48.988
SYZ|29.539|52.590
Bandar Abbas|27.183|56.267
Qeshm Island|26.948|56.270
Hormuz Island|27.065|56.460
TBZ|38.134|46.235
Tabriz|38.080|46.292
""",
    "Turkey": """
SAW|40.899|29.309
Sultanahmet|41.005|28.977
Grand Bazaar|41.010|28.968
Bosphorus Cruise|41.017|28.973
Galata|41.026|28.974
NAV|38.771|34.534
Göreme|38.643|34.829
Uçhisar|38.630|34.805
Ihlara Valley|38.254|34.294
GZT|36.947|37.479
Gaziantep|37.066|37.383
Şanlıurfa|37.167|38.794
Mardin|37.313|40.735
DLM|36.713|28.793
Fethiye|36.622|29.115
Kaş|36.201|29.637
Olympos|36.395|30.473
CKZ|40.137|26.427
Troy|39.957|26.239
Ephesus|37.939|27.341
Pamukkale|37.923|29.125
Cappadocia|38.643|34.829
Mount Nemrut|37.981|38.741
Lake Van|38.321|43.037
Ani|40.508|43.572
""",
    "Mongolia": """
UBN|47.647|106.819
Gandan Monastery|47.922|106.894
Chinggis Khaan Statue|47.808|107.530
Terelj|47.977|107.468
Hustai National Park|47.729|105.895
Kharkhorin|47.198|102.827
Orkhon Waterfall|46.785|101.963
DLZ|43.591|104.430
Yolyn Am|43.490|104.064
Khongoryn Els|43.641|102.120
Flaming Cliffs|44.130|103.724
BYN|46.163|100.704
Tsetserleg|47.476|101.450
Tsenkher Hot Springs|47.321|101.660
MXV|49.663|100.099
Moron|49.636|100.164
Khuvsgul Lake|50.440|100.166
Tsaatan Camps|51.160|99.350
Altai Tavan Bogd|49.116|87.857
""",
    "Uzbekistan": """
TAS|41.258|69.281
Chorsu Bazaar|41.327|69.235
Khast Imam|41.337|69.243
Tashkent Metro|41.313|69.279
SKD|39.701|66.984
Samarkand|39.655|66.975
Bukhara|39.774|64.420
UGC|41.584|60.641
Khiva|41.378|60.360
Chimgan|41.548|70.030
Charvak|41.635|70.052
Ugam-Chatkal|41.429|70.118
NCU|42.488|59.623
Nukus|42.461|59.616
Moynaq|43.768|59.022
Mizdakhan|42.405|59.391
OQN|40.542|70.991
Kokand|40.528|70.942
Margilan|40.471|71.724
""",
    "China": """
PEK|40.080|116.585
Forbidden City|39.916|116.397
Mutianyu Great Wall|40.431|116.570
Temple of Heaven|39.883|116.406
SHA|31.196|121.336
The Bund|31.240|121.490
Yu Garden|31.227|121.492
West Lake|30.242|120.143
CTU|30.578|103.947
Panda Base|30.736|104.145
Leshan|29.545|103.773
Xi'an|34.265|108.954
Terracotta Army|34.385|109.279
KWL|25.218|110.039
Guilin|25.275|110.290
Yangshuo|24.778|110.497
Zhangjiajie|29.117|110.479
KHG|39.542|76.020
Kashgar|39.470|75.989
Turpan|42.947|89.189
Dunhuang|40.139|94.662
XIY|34.447|108.754
Chengdu|30.658|104.064
Lijiang|26.873|100.233
Shanghai|31.230|121.474
""",
    "Egypt": """
SPX|30.110|30.895
Giza Pyramids|29.979|31.134
Grand Egyptian Museum|29.994|31.120
Khan el-Khalili|30.047|31.262
LXR|25.671|32.707
Luxor|25.699|32.639
Edfu|24.978|32.874
Aswan|24.089|32.899
CAI|30.122|31.406
Zamalek|30.063|31.221
Alexandria|31.200|29.918
SSH|27.979|34.395
Dahab|28.499|34.515
Mount Sinai|28.539|33.975
Ras Mohammed|27.731|34.247
Bahariya|28.351|28.863
White Desert|27.271|28.217
Siwa|29.203|25.520
HBE|30.918|29.696
Abu Simbel|22.337|31.626
""",
}

COORDINATES = {}
for country, data in PLACES.items():
    COORDINATES[country] = {}
    for line in data.strip().splitlines():
        name, latitude, longitude = line.replace("−", "-").split("|")
        COORDINATES[country][name] = [float(latitude), float(longitude)]


AIRPORTS = {
    "GIL": ("Gilgit, Pakistan", "Gilgit Airport"),
    "LHE": ("Lahore, Pakistan", "Allama Iqbal International Airport"),
    "KDU": ("Skardu, Pakistan", "Skardu Airport"),
    "PEW": ("Peshawar, Pakistan", "Bacha Khan International Airport"),
    "ISB": ("Islamabad, Pakistan", "Islamabad International Airport"),
    "KHI": ("Karachi, Pakistan", "Jinnah International Airport"),
    "JED": ("Jeddah, Saudi Arabia", "King Abdulaziz International Airport"),
    "ULH": ("AlUla, Saudi Arabia", "AlUla International Airport"),
    "RUH": ("Riyadh, Saudi Arabia", "King Khalid International Airport"),
    "AHB": ("Abha, Saudi Arabia", "Abha International Airport"),
    "MED": ("Madinah, Saudi Arabia", "Prince Mohammad bin Abdulaziz International Airport"),
    "MLE": ("Malé, Maldives", "Velana International Airport"),
    "GAN": ("Gan, Maldives", "Gan International Airport"),
    "HND": ("Tokyo, Japan", "Haneda Airport"),
    "ITM": ("Osaka, Japan", "Osaka Itami Airport"),
    "MMJ": ("Matsumoto, Japan", "Shinshu Matsumoto Airport"),
    "OKD": ("Sapporo, Japan", "Okadama Airport"),
    "IFN": ("Isfahan, Iran", "Isfahan International Airport"),
    "THR": ("Tehran, Iran", "Mehrabad International Airport"),
    "IKA": ("Tehran, Iran", "Imam Khomeini International Airport"),
    "KKS": ("Kashan, Iran", "Kashan Airport"),
    "SYZ": ("Shiraz, Iran", "Shiraz International Airport"),
    "TBZ": ("Tabriz, Iran", "Tabriz International Airport"),
    "SAW": ("Istanbul, Turkey", "Sabiha Gökçen International Airport"),
    "IST": ("Istanbul, Turkey", "Istanbul Airport"),
    "NAV": ("Nevşehir, Turkey", "Nevşehir Kapadokya Airport"),
    "GZT": ("Gaziantep, Turkey", "Gaziantep Oğuzeli International Airport"),
    "DLM": ("Dalaman, Turkey", "Dalaman Airport"),
    "CKZ": ("Çanakkale, Turkey", "Çanakkale Airport"),
    "UBN": ("Ulaanbaatar, Mongolia", "Chinggis Khaan International Airport"),
    "DLZ": ("Dalanzadgad, Mongolia", "Gurvan Saikhan Airport"),
    "BYN": ("Bayankhongor, Mongolia", "Bayankhongor Airport"),
    "MXV": ("Moron, Mongolia", "Moron Airport"),
    "TAS": ("Tashkent, Uzbekistan", "Tashkent International Airport"),
    "SKD": ("Samarkand, Uzbekistan", "Samarkand International Airport"),
    "UGC": ("Urgench, Uzbekistan", "Urgench International Airport"),
    "NCU": ("Nukus, Uzbekistan", "Nukus Airport"),
    "OQN": ("Kokand, Uzbekistan", "Kokand Airport"),
    "PEK": ("Beijing, China", "Beijing Capital International Airport"),
    "SHA": ("Shanghai, China", "Shanghai Hongqiao International Airport"),
    "CTU": ("Chengdu, China", "Chengdu Shuangliu International Airport"),
    "KWL": ("Guilin, China", "Guilin Liangjiang International Airport"),
    "KHG": ("Kashgar, China", "Kashgar Laining International Airport"),
    "XIY": ("Xi’an, China", "Xi’an Xianyang International Airport"),
    "SPX": ("Giza, Egypt", "Sphinx International Airport"),
    "LXR": ("Luxor, Egypt", "Luxor International Airport"),
    "CAI": ("Cairo, Egypt", "Cairo International Airport"),
    "SSH": ("Sharm El Sheikh, Egypt", "Sharm El Sheikh International Airport"),
    "HBE": ("Alexandria, Egypt", "Borg El Arab International Airport"),
    "DXB": ("Dubai, UAE", "Dubai International Airport"),
    "DOH": ("Doha, Qatar", "Hamad International Airport"),
}


NOTES = {
    "Chilas": "Break up the Karakoram Highway drive here and leave enough daylight for the next leg.",
    "Karimabad": "Make this your Hunza base. Walk the lanes below Baltit Fort and check the fort's opening hours before setting out.",
    "Attabad Lake": "Follow the lakeshore and ask a local operator about boat access before paying for a trip.",
    "Passu": "Stop at a safe viewpoint for the Passu Cones before continuing along the valley.",
    "Lahore Fort": "Pair the fort with the mosque nearby and allow time for the walk through the Walled City.",
    "Hegra": "Set aside a timed heritage tour for the carved Nabataean tombs. Check transport from the visitor center when reserving.",
    "Elephant Rock": "See the sandstone formation from the designated viewing area and check the seasonal opening times.",
    "Dhigurah": "Use the village as a local-island base and leave the reef outing flexible for sea conditions.",
    "Hanifaru Bay": "Ask a licensed guide about permit access and seasonal wildlife before making this a fixed boat day.",
    "Fushimi Inari": "Walk through the torii gates and choose a turnaround point that leaves time for the rest of the day.",
    "Kinkaku-ji": "Follow the visitor path around the pond to see the temple from several viewpoints.",
    "Arashiyama": "Combine the bamboo path and riverside on one visit. Leave time to walk back to the station.",
    "Persepolis": "Take a slow circuit of the terraces and reliefs. Carry water and check admission before the drive out.",
    "Göreme": "Give the rock-cut churches and nearby valley paths separate blocks of time.",
    "Ihlara Valley": "Choose the valley walk entrance and exit before setting out. Arrange onward transport at the exit.",
    "Khongoryn Els": "Plan the dune walk around heat and wind, with the camp and road transfer arranged in advance.",
    "Samarkand": "Start with the Registan and use the rest of the day for nearby streets and monuments.",
    "Bukhara": "Base the visit around the historic center. Walk between the squares and leave an evening free for the old town.",
    "Mutianyu Great Wall": "Check the access shuttle and choose a wall section that fits your walking pace.",
    "Giza Pyramids": "Start at the plateau entrance and choose the outdoor circuit before adding any separate interior visit.",
    "Luxor": "Group the east-bank temples and west-bank sights separately to leave time for crossing the Nile.",
}

SOURCES = {
    "Hegra": "https://www.experiencealula.com/en/things-to-do/experiences/hegra-day-tour",
    "Samarkand": "https://www.visituzbek.uz/tr/travel-guide/things-to-do-in-samarkand",
    "Fushimi Inari": "https://www.japan.travel/en/spot/1128/",
    "Mutianyu Great Wall": "https://en.mutianyugreatwall.com/",
}

VISIT_TIMES = {"Fushimi Inari": "2–3 hours for the full mountain loop"}
ITINERARIES = PAKISTAN_ITINERARIES | SAUDI_ITINERARIES | MALDIVES_ITINERARIES | JAPAN_ITINERARIES
ITINERARY_EVIDENCE = {
    "Pakistan": PAKISTAN_EVIDENCE,
    "Saudi Arabia": SAUDI_EVIDENCE,
    "Maldives": MALDIVES_EVIDENCE,
    "Japan": JAPAN_EVIDENCE,
}
ITINERARY_CHECK_DATE = "7 December 2026"

LOCAL_RATES_PER_USD = {"PKR": USD_TO_PKR, "SAR": Decimal("3.75"), "JPY": Decimal("160.94")}
LOCAL_RATE_SOURCES = {
    "SAR": "https://www.sama.gov.sa/en-US/MediaCenter/News/Pages/news-557.aspx",
    "JPY": "https://www.boj.or.jp/statistics/market/forex/fxdaily/fxlist/fx261204.pdf#page=1",
}


def checkpoint(package, stop_number):
    """Find a numbered stop in one package, counting the arrival airport as 1."""
    route = package["route"]
    if not 1 <= stop_number <= len(route):
        raise IndexError("Stop number is outside the package route.")
    country = package["country"]
    stop = route[stop_number - 1]
    position = COORDINATES[country].get(stop)
    airport = AIRPORTS.get(stop)
    name = f"{airport[1]} ({stop})" if airport else stop
    if airport:
        description = ("Start at the catalog gateway and allow time for the first transfer." if stop_number == 1
                       else "Return to the gateway and leave a buffer before the departure.")
    else:
        description = NOTES.get(stop, f"Leave time for this stop in {country} and confirm local access and onward transport.")
    map_source = ""
    if position:
        latitude, longitude = position
        map_source = "https://www.openstreetmap.org/?" + urlencode({"mlat": latitude, "mlon": longitude}) + f"#map=12/{latitude}/{longitude}"
    point = {
        "package_id": package["id"],
        "stop_number": stop_number,
        "name": name,
        "position": position,
        "time": VISIT_TIMES.get(stop, "TBD"),
        "usd": None,
        "description": description,
        "source": SOURCES.get(stop, map_source),
    }
    itinerary = ITINERARIES.get(package["id"])
    if itinerary is None:
        return point

    point.update(itinerary["stops"][stop_number - 1])
    record = ITINERARY_EVIDENCE[country][stop]
    point["evidence"] = record
    point["map_source"] = map_source
    fee = record["fee"]
    if fee is not None:
        local_rate = LOCAL_RATES_PER_USD[fee["currency"]]
        point["usd"] = Decimal(fee["amount"]) / local_rate
    return point


def route_checkpoints(package):
    """Add daily text and connection advice to the numbered map checkpoints."""
    package_id = package["id"]
    points = [checkpoint(package, number) for number in range(1, len(package["route"]) + 1)]
    if package_id in PAKISTAN_ITINERARIES:
        return points

    legs = ROUTE_LEGS.get(package_id)
    if legs:
        first_day = 1
        outline = PACKAGE_PLANNING[package_id]
        for point, (next_day, onward, confirmation) in zip(points, legs):
            point.update(first_day=first_day, last_day=max(first_day, next_day - 1),
                         onward=onward, confirmation=confirmation)
            first_day = next_day
        for point, visit in zip(points[1:-1], outline["visits"]):
            point["description"] = visit
        points[0]["description"] = ""
        points[-1].update(description="", last_day=package["days"])
    else:
        for index, extra in enumerate(RESEARCHED_LEG_NOTES[package_id]):
            point, destination = points[index:index + 2]
            point["onward"] += " " + extra
            before_arrival = destination["evidence"]["gap"]
            if destination is points[-1]:
                before_arrival = ("Check that the last ride reaches the departure terminal on your ticket. "
                                  "Allow time for check-in after any station, road or pier connection.")
            if index == 0:
                before_arrival = point["evidence"]["gap"] + " " + before_arrival
            point["confirmation"] = before_arrival

    points[-1].update(
        first_day=package["days"], onward="",
        confirmation="Recheck your departure terminal and carrier’s check-in time. Keep the pickup address and transport booking handy if the return is delayed.",
    )
    daily_plans = DAILY_PLANS[package_id]
    day = 1
    for index, point in enumerate(points):
        stop_days = range(day, point["last_day"] + 1)
        point["description"] = "\n".join(
            line for line in [point["description"], *daily_paragraphs(daily_plans, stop_days)] if line
        )
        day = max(day, stop_days.stop)
        if index + 1 < len(points):
            next_day = points[index + 1]["first_day"]
            if day < next_day:
                point["onward"] = "\n".join([point["onward"], *daily_paragraphs(daily_plans, range(day, next_day))])
                day = next_day
    return points


def daily_paragraphs(plans, numbers):
    return [f"Day {number}. {plans[number - 1]}" for number in numbers]
