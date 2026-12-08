"""Export geographic route cards from Natural Earth and OpenStreetMap data."""

import argparse
import json
from html import escape
from math import cos, floor, log10, radians
from pathlib import Path
from subprocess import run
import sys
from tempfile import gettempdir
from textwrap import wrap
from time import monotonic, sleep
from urllib.error import HTTPError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from catalog import PACKAGES, PACKAGES_BY_ID
from data.routes import AIRPORTS, COORDINATES


OUTPUT = ROOT / "public" / "assets" / "routes"
EARTH = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/"
ROUTER = "https://routing.openstreetmap.de/routed-car"
USER_AGENT = "Safarnama-static-maps/1.0 (university travel demo)"
LAYERS = ("land", "minor_islands", "reefs", "lakes", "rivers_lake_centerlines", "urban_areas", "roads", "populated_places")
WIDTH, HEIGHT = 1200, 690
INK, MUTED = "#25213f", "#59576c"
ROAD, CONNECTION = "#563bb6", "#9e4d6b"

# Legs are numbered from the checkpoint at which they begin.
# These cross water, climb to mountain sites, or use a multi-day trail.
UNROUTED = {
    "PK6": {3, 4, 5}, "IR4": {1, 2, 3},
    "MV1": {2, 3, 4}, "MV2": {1, 2, 3, 4}, "MV3": {1, 2, 3, 4},
    "MV4": {2, 3, 4}, "MV5": {2, 3, 4}, "MV6": {1, 2, 3, 4},
    "MN5": {3, 4}, "MN6": {3, 4},
}

# Regional pins can sit beyond the last publicly mapped access road.
APPROACH_METERS = {"Askole": 16_000, "Deosai Plains": 8_000, "Khongoryn Els": 10_000, "Ugam-Chatkal": 9_000}


def download(url, path):
    if path.is_file():
        return json.loads(path.read_bytes())
    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=50) as response:
        data = response.read()
    parsed = json.loads(data)
    path.write_bytes(data)
    return parsed


def position(package, stop):
    latitude, longitude = COORDINATES[package["country"]][stop]
    return longitude, latitude


def polyline(encoded):
    """OSRM polyline6 stores latitude and longitude as signed deltas."""
    points = []
    latitude = longitude = value = shift = 0
    parts = []
    for character in encoded:
        byte = ord(character) - 63
        value |= (byte & 31) << shift
        if byte & 32:
            shift += 5
            continue
        parts.append(~(value >> 1) if value & 1 else value >> 1)
        value = shift = 0
        if len(parts) == 2:
            latitude += parts[0]
            longitude += parts[1]
            points.append((longitude / 1_000_000, latitude / 1_000_000))
            parts.clear()
    return points


class Router:
    def __init__(self, cache, address):
        self.cache = cache
        self.address = address
        self.last_request = 0

    def response(self, points):
        coordinates = ";".join(f"{lon:.6f},{lat:.6f}" for lon, lat in points)
        cache_key = coordinates.replace(";", "_").replace(",", "_")
        path = self.cache / f"road-{cache_key}.json"
        if not path.is_file():
            sleep(max(0, self.last_request + 1.1 - monotonic()))
            self.last_request = monotonic()
        url = (f"{self.address}/route/v1/driving/{coordinates}"
               "?geometries=polyline6&overview=false&steps=true&continue_straight=false")
        try:
            return download(url, path)
        except HTTPError as error:
            if error.code != 400:
                raise
            data = error.read()
            result = json.loads(data)
            if result.get("code") not in {"NoRoute", "NoSegment"}:
                raise
            path.write_bytes(data)
            return result

    def legs(self, access_points):
        points = [point for point, _ in access_points]
        result = self.response(points)
        if result["code"] != "Ok":
            if len(points) == 2:
                return [[("connection", points)]]
            return [self.legs(pair)[0] for pair in zip(access_points, access_points[1:])]

        legs = result["routes"][0]["legs"]
        waypoints = result["waypoints"]
        routes = []
        for index, leg in enumerate(legs):
            start, end = points[index:index + 2]
            snapped = waypoints[index:index + 2]
            matching_access = access_points[index:index + 2]
            if any(point["distance"] > limit for point, (_, limit) in zip(snapped, matching_access)):
                routes.append([("connection", [start, end])])
                continue
            steps = []
            for step in leg["steps"]:
                coords = polyline(step["geometry"])
                if len(coords) < 2:
                    continue
                mode = "road" if step["mode"] == "driving" else "connection"
                if steps and steps[-1][0] == mode:
                    steps[-1][1].extend(coords)
                else:
                    steps.append((mode, coords))
            if not steps:
                routes.append([("connection", [start, end])])
                continue
            if snapped[0]["distance"] > 140:
                steps.insert(0, ("connection", [start, steps[0][1][0]]))
            if snapped[1]["distance"] > 140:
                steps.append(("connection", [steps[-1][1][-1], end]))
            routes.append(steps)
        return routes


def route_legs(package, points, router):
    blocked = UNROUTED.get(package["id"], set())
    access_points = [(point, APPROACH_METERS.get(stop, 3500)) for point, stop in zip(points, package["route"])]
    legs = []
    start = 0
    for leg_number in sorted(blocked):
        split = leg_number - 1
        if split > start:
            legs.extend(router.legs(access_points[start:split + 1]))
        legs.append([("connection", points[split:split + 2])])
        start = split + 1
    if start < len(points) - 1:
        legs.extend(router.legs(access_points[start:]))
    if package["id"] == "PK6":
        # The trekking return retraces Concordia and Askole before the road pickup.
        legs[-1] = []
        for outward_leg in reversed(legs[:-1]):
            legs[-1].extend((mode, part[::-1]) for mode, part in reversed(outward_leg))
    return legs


def bounds(points):
    xs, ys = zip(*points)
    return min(xs), min(ys), max(xs), max(ys)


def frame(points):
    west, south, east, north = bounds(points)
    middle_x, middle_y = (west + east) / 2, (south + north) / 2
    longitude_factor = cos(radians(middle_y))
    scale = min(960 / max((east - west) * longitude_factor, .055),
                460 / max(north - south, .035))
    center_y = 338

    def project(point):
        longitude, latitude = point
        return WIDTH / 2 + (longitude - middle_x) * longitude_factor * scale, center_y - (latitude - middle_y) * scale

    horizontal = WIDTH / 2 / (scale * longitude_factor)
    viewport = (middle_x - horizontal, middle_y - (HEIGHT - center_y) / scale,
                middle_x + horizontal, middle_y + center_y / scale)
    return project, viewport, scale


def visible(extent, viewport):
    west, south, east, north = extent
    return west < viewport[2] and east > viewport[0] and south < viewport[3] and north > viewport[1]


def path(points, project):
    projected = [project(point) for point in points]
    drawn = [projected[0]]
    for x, y in projected[1:-1]:
        px, py = drawn[-1]
        if abs(x - px) + abs(y - py) >= .75:
            drawn.append((x, y))
    drawn.append(projected[-1])
    return "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in drawn)


def features(cache, layer):
    data = download(EARTH + f"ne_10m_{layer}.geojson", cache / f"{layer}.geojson")
    shapes = []
    for item in data["features"]:
        geometry = item["geometry"]
        if geometry is None:
            continue
        coordinates = geometry["coordinates"]
        kind = geometry["type"]
        properties = item["properties"]
        if kind in {"Polygon", "MultiPolygon"}:
            polygons = [coordinates] if kind == "Polygon" else coordinates
            shapes.extend((bounds(rings[0]), rings, "area", properties) for rings in polygons)
        elif kind in {"LineString", "MultiLineString"}:
            lines = [coordinates] if kind == "LineString" else coordinates
            shapes.extend((bounds(line), [line], "line", properties) for line in lines)
        elif kind == "Point":
            shapes.append((bounds([coordinates]), [[coordinates]], "point", properties))
    return shapes


def background(layers, project, viewport):
    paper = {
        "land": ("#f2f0e6", "#93b9c4", 1.5),
        "minor_islands": ("#f2f0e6", "#93b9c4", 1.2),
        "reefs": ("#9cdbc9", "#9cdbc9", 1.0),
        "urban_areas": ("#e5ded3", "none", 0),
        "lakes": ("#cbe6ee", "#93b9c4", 1.2),
        "rivers_lake_centerlines": ("none", "#93bdca", 1.4),
        "roads": ("none", "#c5ad94", 1.1),
    }
    pieces = []
    for layer, (fill, stroke, line_width) in paper.items():
        paths = []
        for extent, rings, kind, _ in layers[layer]:
            if not visible(extent, viewport):
                continue
            close = "Z" if kind == "area" else ""
            paths.append("".join(path(ring, project) + close for ring in rings if len(ring) >= 2))
        pieces.append(f'<path d="{"".join(paths)}" fill="{fill}" stroke="{stroke}" '
                      f'stroke-width="{line_width}" fill-rule="evenodd"/>')
    return "".join(pieces)


def labels(package, projections, layers, project, viewport):
    # One pin represents stops at the same airport. Each label gets its own space.
    pins = {}
    for index, (stop, point) in enumerate(zip(package["route"], projections), 1):
        pins.setdefault(stop, (point, []))[1].append(index)
    boxes = [(14, 14, 325, 91), (1118, 15, 1180, 105), (0, 610, WIDTH, HEIGHT)]
    for (x, y), _ in pins.values():
        boxes.append((x - 11, y - 11, x + 11, y + 11))

    leaders, markers, cards = [], [], []
    for stop, ((x, y), numbers) in pins.items():
        name = AIRPORTS[stop][1] if stop in AIRPORTS else stop
        lines = wrap(name, 24, break_long_words=False, break_on_hyphens=False)
        width = max(len(line) for line in lines) * 11 + 49
        height = 19 * len(lines) + 20
        candidates = []
        for gap in (17, 30, 47, 70, 100, 145, 195, 245):
            candidates.extend([(x + gap, y - height / 2), (x - gap - width, y - height / 2),
                               (x - width / 2, y - gap - height), (x - width / 2, y + gap),
                               (x + gap, y - gap - height), (x - gap - width, y + gap),
                               (x + gap, y + gap), (x - gap - width, y - gap - height)])
        for left, top in candidates:
            box = (left, top, left + width, top + height)
            if 12 <= left and 12 <= top and box[2] <= WIDTH - 12 and box[3] <= 607:
                if not any(visible(box, occupied) for occupied in boxes):
                    break
        else:
            left = max(12, min(WIDTH - 12 - width, x - width / 2))
            top = max(100, min(606 - height, y + 27))
            box = (left, top, left + width, top + height)
        boxes.append(box)
        anchor_x = max(left, min(left + width, x))
        anchor_y = max(top, min(top + height, y))
        text = "".join(f'<text x="{left + 40:.1f}" y="{top + 24 + index * 19:.1f}">{escape(line)}</text>'
                       for index, line in enumerate(lines))
        fill = "#efccea" if stop in AIRPORTS else "#92def0"
        number = "/".join(str(n) for n in numbers)
        size = 11 if len(number) > 1 else 15
        badge_x, badge_y = left + 20, top + height / 2
        leaders.append(f'<path d="M{x:.1f},{y:.1f} L{anchor_x:.1f},{anchor_y:.1f}" stroke="#68617d" stroke-width="1.6"/>')
        markers.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{fill}" stroke="{INK}" stroke-width="1.5"/>')
        cards.append(f'<rect x="{left:.1f}" y="{top:.1f}" width="{width}" height="{height}" rx="9" '
                     f'fill="#fffdf9" stroke="#a9a2bb"/><g fill="{INK}" font-weight="bold" font-size="17">{text}</g>'
                     f'<circle cx="{badge_x:.1f}" cy="{badge_y:.1f}" r="14" fill="{fill}"/>'
                     f'<text x="{badge_x:.1f}" y="{badge_y + size * .34:.1f}" text-anchor="middle" '
                     f'font-weight="bold" font-size="{size}">{number}</text>')

    towns = []
    places = sorted(layers["populated_places"], key=lambda item: item[3]["SCALERANK"])
    for extent, rings, _, props in places:
        if len(towns) == 9:
            break
        if not visible(extent, viewport):
            continue
        name = props["NAME_EN"] or props["NAME"]
        if name in pins:
            continue
        x, y = project(rings[0][0])
        box = (x - 4, y - 14, x + 15 + len(name) * 7, y + 6)
        if x < 20 or box[2] > WIDTH - 20 or y < 26 or y > 587:
            continue
        if any(visible(box, occupied) for occupied in boxes):
            continue
        boxes.append(box)
        towns.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.7" fill="#666174"/>'
                     f'<text x="{x + 7:.1f}" y="{y + 4:.1f}" font-size="14" fill="{MUTED}">{escape(name)}</text>')
    return "".join(towns + leaders + markers + cards)


def scale_bar(pixels_per_degree):
    pixels_per_km = pixels_per_degree / 111.2
    available = 115 / pixels_per_km
    unit = 10 ** floor(log10(available))
    km = max(unit * step for step in (1, 2, 5) if unit * step <= available)
    width = km * pixels_per_km
    caption = f"{km:g} km" if km >= 1 else f"{km * 1000:g} m"
    return (f'<path d="M36 663 v-6 M36 660 h{width:.1f} m0 -3 v6" stroke="{INK}" stroke-width="1.6"/>'
            f'<text x="{46 + width:.1f}" y="664" font-size="12" fill="{MUTED}">{caption}</text>')


def route_svg(package, points, legs, layers):
    geometry = [coordinate for leg in legs for _, part in leg for coordinate in part]
    project, viewport, scale = frame(points + geometry)
    base = background(layers, project, viewport)
    linework = {"road": [], "connection": []}
    drawn = set()
    for leg in legs:
        for mode, part in leg:
            points_in_order = tuple(tuple(point) for point in part)
            key = (mode, min(points_in_order, points_in_order[::-1]))
            if key in drawn:
                continue
            drawn.add(key)
            linework[mode].append(path(part, project))
    paths = []
    for mode, color in (("connection", CONNECTION), ("road", ROAD)):
        drawing = "".join(linework[mode])
        dash = ' stroke-dasharray="11 9"' if mode == "connection" else ""
        paths.append(f'<path d="{drawing}" stroke="#fffdf9" stroke-width="12"{dash}/>'
                     f'<path d="{drawing}" stroke="{color}" stroke-width="6"{dash}/>')
    marker_art = labels(package, list(map(project, points)), layers, project, viewport)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <rect width="{WIDTH}" height="{HEIGHT}" fill="#cbe6ee"/>
  <g font-family="DejaVu Sans, sans-serif" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">
    {base}
    <g fill="none">{"".join(paths)}</g>
    {marker_art}
    <rect x="16" y="16" width="295" height="72" rx="16" fill="#fffdf9" stroke="#bab3c3"/>
    <text x="34" y="48" font-size="24" font-weight="bold">{escape(package["country"])}</text>
    <text x="34" y="71" fill="{MUTED}" font-size="15">{package["id"]} · Route checkpoints</text>
    <path d="M1148 75 V29 M1139 46 L1148 29 L1157 46" fill="none" stroke="{INK}" stroke-width="2.3"/>
    <text x="1148" y="96" text-anchor="middle" font-size="15" font-weight="bold">N</text>
    <rect x="16" y="613" width="1168" height="61" rx="14" fill="#fffdf9" stroke="#bab3c3"/>
    <path d="M36 637 h40" stroke="{ROAD}" stroke-width="6"/>
    <text x="87" y="643" font-size="16">Mapped road</text>
    <path d="M254 637 h40" stroke="{CONNECTION}" stroke-width="6" stroke-dasharray="8 7"/>
    <text x="305" y="643" font-size="16">Other or unverified connection</text>
    {scale_bar(scale)}
    <text x="1163" y="643" text-anchor="end" fill="{MUTED}" font-size="15">Natural Earth · © OpenStreetMap contributors · OSRM</text>
    <text x="1163" y="662" text-anchor="end" fill="{MUTED}" font-size="13">openstreetmap.org/copyright</text>
  </g>
</svg>'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packages", nargs="*", metavar="PACKAGE", help="optional package IDs to export")
    parser.add_argument("--cache", type=Path, default=Path(gettempdir()) / "safarnama-map-cache")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--router", default=ROUTER)
    options = parser.parse_args()
    packages = [PACKAGES_BY_ID[key.upper()] for key in options.packages] if options.packages else PACKAGES
    options.cache.mkdir(parents=True, exist_ok=True)
    options.output.mkdir(parents=True, exist_ok=True)
    router = Router(options.cache, options.router.rstrip("/"))

    routes = []
    for package in packages:
        points = [position(package, stop) for stop in package["route"]]
        legs = route_legs(package, points, router)
        count = sum(any(mode == "road" for mode, _ in leg) for leg in legs)
        print(f'{package["id"]}: {count}/{len(legs)} legs with road routing', flush=True)
        routes.append((package, points, legs))

    layers = {layer: features(options.cache, layer) for layer in LAYERS}
    for package, points, legs in routes:
        image = options.output / f'{package["id"].lower()}.png'
        temp_image = image.with_suffix(".part")
        run(["rsvg-convert", "--output", str(temp_image)], input=route_svg(package, points, legs, layers).encode(), check=True)
        temp_image.replace(image)
    print(f"Drew {len(routes)} geographic route maps.", flush=True)


if __name__ == "__main__":
    main()
