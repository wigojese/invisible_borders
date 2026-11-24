#!/usr/bin/env python3
"""Build the five-round pilot's SVG geometry from the archived Natural Earth source."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform, unary_union

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_DIR = ROOT / "data/geography/natural-earth-5.1.1"
SOURCE_SHA = "3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb"
SOURCE_URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_countries.geojson"
MAP_UNITS_SHA = "b8d421aca6e9e08e8cdf09cc26af111cc3e0deba4fe915611d58ade71e8a4db0"
DISPUTED_LINES_SHA = "1c4493dd213af9f02234f7385969b3b49a1095d6bbe80d90776af91ad442f396"
# Split countries whose Admin 0 feature includes map units with another region code.
SPLIT_COUNTRIES = {"FRA": "FXX", "NZL": "NZL"}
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


def export_feature(row, feature_id):
    properties = row["properties"]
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


def read_source(layer, expected_sha):
    archive = ARCHIVE_DIR / f"ne_50m_{layer}.geojson.gz"
    raw = gzip.decompress(archive.read_bytes())
    if hashlib.sha256(raw).hexdigest() != expected_sha:
        raise ValueError(f"{layer} does not match the pinned SHA-256")
    return json.loads(raw)["features"]


def export_disputed_line(row):
    line = shape(row["geometry"])
    if line.is_empty or not line.is_valid or line.geom_type != "LineString":
        raise ValueError("Unexpected disputed boundary geometry")
    points = [svg_point(*TRANSFORMER.transform(x, y)) for x, y in line.coords]
    return {"id": row["properties"]["NE_ID"],
            "path": "M" + "L".join(f"{x:g},{y:g}" for x, y in points)}


def build():
    rows = read_source("admin_0_countries", SOURCE_SHA)
    by_id = {row["properties"]["ADM0_A3"]: row for row in rows}
    if len(by_id) != len(rows):
        raise ValueError("Natural Earth ADM0_A3 identifiers are not unique")
    map_units = {}
    for row in read_source("admin_0_map_units", MAP_UNITS_SHA):
        map_units.setdefault(row["properties"]["ADM0_A3"], []).append(row)
    features = {key: export_feature(by_id[key], key) for key in sorted(by_id)}
    legacy = json.loads((PUBLIC / "stage11_five_rounds.json").read_bytes())
    roster = {}
    audit_rows = []
    for code, territory in sorted(legacy["roster"].items()):
        admin_id = territory["iso3"]
        properties = by_id[admin_id]["properties"]
        # France uses a Natural Earth Admin-0 ID and an extended ISO field.
        iso2 = properties["ISO_A2_EH"] if code == "FR" else properties["ISO_A2"]
        if iso2 != code:
            raise ValueError(f"Candidate {code} does not match Natural Earth feature {admin_id}")
        units = sorted(map_units[admin_id], key=lambda row: row["properties"]["GU_A3"])
        if not shape(by_id[admin_id]["geometry"]).equals(
            unary_union([shape(unit["geometry"]) for unit in units])
        ):
            raise ValueError(f"Map units do not reconstruct {admin_id}")
        feature_id = admin_id
        rendered_units = []
        if admin_id in SPLIT_COUNTRIES:
            del features[admin_id]
            for unit in units:
                properties = unit["properties"]
                unit_id = properties["GU_A3"]
                if unit_id in features:
                    raise ValueError(f"Map unit duplicates feature ID {unit_id}")
                features[unit_id] = export_feature(unit, unit_id)
                rendered_units.append(unit_id)
                if unit_id == SPLIT_COUNTRIES[admin_id]:
                    if properties["ISO_A2"] != code:
                        raise ValueError(f"Wrong selectable map unit for {code}")
                    feature_id = unit_id
            if feature_id not in rendered_units:
                raise ValueError(f"Missing selectable map unit for {code}")
        elif any(unit["properties"]["ISO_A2_EH"] != code for unit in units):
            raise ValueError(f"{admin_id} includes map units with different region codes")
        item = {"featureId": feature_id, "name": territory["name"],
                "point": features[feature_id]["point"]}
        if code in MARKER_OFFSETS:
            item["markerOffset"] = MARKER_OFFSETS[code]
        roster[code] = item
        audit_rows.append([code, territory["name"], admin_id,
                           ",".join(unit["properties"]["GU_A3"] for unit in units),
                           feature_id, ",".join(x for x in rendered_units if x != feature_id),
                           "yes" if code in MARKER_OFFSETS else "no",
                           ",".join(round_["id"] for round_ in legacy["pilots"] if code in round_["eligible"])])
    for pilot in legacy["pilots"]:
        if not set(pilot["answers"]) <= set(pilot["eligible"]) <= roster.keys():
            raise ValueError(f"Invalid candidate or answer codes in {pilot['id']}")
    disputed_lines = [export_disputed_line(row) for row in
                      read_source("admin_0_boundary_lines_disputed_areas", DISPUTED_LINES_SHA)]
    if len({line["id"] for line in disputed_lines}) != len(disputed_lines):
        raise ValueError("Disputed boundary line IDs are not unique")
    return {"format": "invisible-borders/natural-earth-50m-pilot/v2",
            "status": legacy["status"], "viewBox": [0, 0, WIDTH, HEIGHT],
            "projection": "Equal Earth EPSG:8857",
            "source": {"dataset": "Natural Earth Admin 0 Countries", "scale": "1:50m",
                       "upstreamRelease": "5.1.1", "url": SOURCE_URL, "sha256": SOURCE_SHA,
                       "license": "Public domain", "productionBlocked": True},
            "features": [features[key] for key in sorted(features)],
            "disputedLines": sorted(disputed_lines, key=lambda line: line["id"]),
            "roster": roster, "pilots": legacy["pilots"]}, audit_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify the checked-in output byte for byte")
    parser.add_argument("--audit-output", type=Path, help="Write the candidate crosswalk as TSV")
    args = parser.parse_args()
    bundle, audit_rows = build()
    encoded = (json.dumps(bundle, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    if args.check:
        if OUT.read_bytes() != encoded:
            raise SystemExit("Generated geography differs from the committed bundle")
    else:
        OUT.write_bytes(encoded)
    if args.audit_output:
        headings = ["Region", "Pilot label", "Admin 0", "Source map units", "Selectable feature",
                    "Separated context", "Marker", "Eligible round IDs"]
        args.audit_output.write_text("\n".join("\t".join(row) for row in [headings, *audit_rows]) + "\n",
                                     encoding="utf-8")
    print(f"{len(bundle['features'])} features; {len(bundle['roster'])} candidates; "
          f"{len(bundle['pilots'])} unchanged rounds; {len(encoded)} bytes")


if __name__ == "__main__":
    main()
