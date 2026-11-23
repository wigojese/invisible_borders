#!/usr/bin/env python3
"""Build the five-round pilot's SVG geometry from the archived Natural Earth source."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "data/geography/natural-earth-5.1.1/ne_50m_admin_0_countries.geojson.gz"
SOURCE_SHA = "3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb"
SOURCE_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_countries.geojson"
PUBLIC = ROOT / "public/data/geo"
OUT = PUBLIC / "natural_earth_50m_pilot.json"
WIDTH, HEIGHT = 900, 452
TRANSFORMER = Transformer.from_crs("EPSG:4326", "EPSG:8857", always_xy=True)
MAX_X, MAX_Y = TRANSFORMER.transform(180, 85)
SCALE = min((WIDTH - 40) / (2 * MAX_X), (HEIGHT - 40) / (2 * MAX_Y))
# Keep small candidate countries tappable at the world extent.
MARKER_OFFSETS = {"SG": [0, 0], "BH": [-12, -12], "QA": [12, 12]}


def svg_point(x, y):
    return [round(WIDTH / 2 + x * SCALE, 3), round(HEIGHT / 2 - y * SCALE, 3)]


def ring_path(ring):
    points = [tuple(svg_point(x, y)) for x, y in ring.coords[:-1]]
    if len(set(points)) < 3:
        raise ValueError("A source ring collapsed at SVG coordinate precision")
    if any(not (0 <= x <= WIDTH and 0 <= y <= HEIGHT) for x, y in points):
        raise ValueError("A source ring is outside the SVG viewport")
    return "M" + "L".join(f"{x:g},{y:g}" for x, y in points) + "Z"


def export_feature(row):
    properties = row["properties"]
    feature_id = properties["ADM0_A3"]
    original = shape(row["geometry"])
    if original.is_empty or not original.is_valid or original.geom_type not in {"Polygon", "MultiPolygon"}:
        raise ValueError(f"Invalid source geometry for {feature_id}")
    polygons = original.geoms if original.geom_type == "MultiPolygon" else [original]
    for polygon in polygons:
        for ring in (polygon.exterior, *polygon.interiors):
            if any(abs(a[0] - b[0]) > 180.01 for a, b in zip(ring.coords, ring.coords[1:])):
                raise ValueError(f"Unsplit antimeridian segment in {feature_id}")
    projected = transform(TRANSFORMER.transform, original)
    polygons = projected.geoms if projected.geom_type == "MultiPolygon" else [projected]
    path = "".join(ring_path(ring) for polygon in polygons
                   for ring in (polygon.exterior, *polygon.interiors))
    main = max(polygons, key=lambda polygon: polygon.area)
    point = main.representative_point()
    return {"id": feature_id, "name": properties["NAME_EN"] or properties["ADMIN"],
            "path": path, "point": svg_point(point.x, point.y)}


def build():
    raw = gzip.decompress(ARCHIVE.read_bytes())
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA:
        raise ValueError("The archived Natural Earth bytes do not match the pinned SHA-256")
    rows = json.loads(raw)["features"]
    by_id = {row["properties"]["ADM0_A3"]: row for row in rows}
    if len(by_id) != len(rows):
        raise ValueError("Natural Earth ADM0_A3 identifiers are not unique")
    features = {key: export_feature(by_id[key]) for key in sorted(by_id)}
    legacy = json.loads((PUBLIC / "stage11_five_rounds.json").read_bytes())
    roster = {}
    for code, territory in sorted(legacy["roster"].items()):
        feature_id = territory["iso3"]
        properties = by_id[feature_id]["properties"]
        # France uses a Natural Earth Admin-0 ID and an extended ISO field.
        iso2 = properties["ISO_A2_EH"] if code == "FR" else properties["ISO_A2"]
        if iso2 != code:
            raise ValueError(f"Candidate {code} does not match Natural Earth feature {feature_id}")
        item = {"featureId": feature_id, "name": territory["name"],
                "point": features[feature_id]["point"]}
        if code in MARKER_OFFSETS:
            item["markerOffset"] = MARKER_OFFSETS[code]
        roster[code] = item
    for pilot in legacy["pilots"]:
        if not set(pilot["answers"]) <= set(pilot["eligible"]) <= roster.keys():
            raise ValueError(f"Invalid candidate or answer codes in {pilot['id']}")
    return {"format": "invisible-borders/natural-earth-50m-pilot/v1",
            "status": legacy["status"], "viewBox": [0, 0, WIDTH, HEIGHT],
            "projection": "Equal Earth EPSG:8857",
            "source": {"dataset": "Natural Earth Admin 0 Countries", "scale": "1:50m",
                       "upstreamRelease": "5.1.1", "url": SOURCE_URL, "sha256": SOURCE_SHA,
                       "license": "Public domain", "productionBlocked": True},
            "features": list(features.values()), "roster": roster, "pilots": legacy["pilots"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the checked-in output byte for byte")
    args = parser.parse_args()
    bundle = build()
    encoded = (json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    if args.check:
        if OUT.read_bytes() != encoded:
            raise SystemExit("Generated geography differs from the committed bundle")
    else:
        OUT.write_bytes(encoded)
    print(f"{len(bundle['features'])} features; {len(bundle['roster'])} candidates; "
          f"{len(bundle['pilots'])} unchanged rounds; {len(encoded)} bytes")


if __name__ == "__main__":
    main()
