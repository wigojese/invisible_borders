#!/usr/bin/env python3
"""Recompute the fixed pilot's answers from archived upstream CLDR 49."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data/cldr/49"
PUBLIC = ROOT / "public/data/geo"
FIELDS = {"firstDay": "day", "weekendStart": "day", "minDays": "count"}
PROPERTIES = {
    "ib-cldr49-001": ("firstDay", "sun"),
    "ib-cldr49-002": ("firstDay", "sat"),
    "ib-cldr49-003": ("weekendStart", "fri"),
    "ib-cldr49-004": ("minDays", "4"),
    "ib-cldr49-005": ("weekendStart", "sat"),
}


def checked_bytes():
    provenance = json.loads((SOURCE / "sources.json").read_bytes())
    originals = {}
    for name, entry in provenance["files"].items():
        original = (SOURCE / name).read_bytes()
        digest = hashlib.sha256(original).hexdigest()
        if digest != entry["sha256"]:
            raise ValueError(f"{name} SHA-256 mismatch: {digest}")
        originals[name] = original
    return originals


def xml_tables(original):
    root = ET.fromstring(original)
    week_data = root.find("weekData")
    if week_data is None:
        raise ValueError("Missing XML weekData")
    tables = {field: {} for field in FIELDS}
    for row in week_data:
        if row.tag not in tables:
            continue
        table = tables[row.tag]
        alternate = row.get("alt")
        suffix = f"-alt-{alternate}" if alternate else ""
        for territory in row.attrib["territories"].split():
            key = territory + suffix
            if key in table:
                raise ValueError(f"Duplicate {row.tag} key {key}")
            table[key] = row.attrib[FIELDS[row.tag]]
    return tables


def classify(xml, published):
    expected_defaults = {"firstDay": "mon", "weekendStart": "sat", "minDays": "1"}
    for field, default in expected_defaults.items():
        if xml[field] != published[field] or xml[field].get("001") != default:
            raise ValueError(f"{field}: XML/JSON equality or 001 fallback check failed")
    if xml["firstDay"].get("GB") != "mon" or xml["firstDay"].get("GB-alt-variant") != "sun":
        raise ValueError("GB base/variant distinction failed")

    pilot = json.loads((PUBLIC / "natural_earth_50m_pilot.json").read_bytes())
    if {item["id"] for item in pilot["pilots"]} != PROPERTIES.keys() or len(pilot["pilots"]) != 5:
        raise ValueError("Unexpected round set in the compiled app's data")
    records = []
    for item in pilot["pilots"]:
        round_id = item["id"]
        field, target = PROPERTIES[round_id]
        answers = set()
        for code in item["eligible"]:
            source_key = code if code in xml[field] else "001"
            value = xml[field][source_key]
            match = value == target
            if match:
                answers.add(code)
            records.append((round_id, code, field, target, source_key, value, "yes" if match else "no"))
        if len(item["eligible"]) != len(set(item["eligible"])) or len(item["eligible"]) != 16:
            raise ValueError(f"{round_id}: expected 16 unique candidates")
        if answers != set(item["answers"]):
            raise ValueError(f"{round_id}: source vs. fixture mismatch: {sorted(answers ^ set(item['answers']))}")
        print(f"{round_id}: {len(item['eligible'])} checked, {len(answers)} matches")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the per-candidate TSV")
    args = parser.parse_args()
    originals = checked_bytes()
    published = json.loads(originals["weekData.json"])["supplemental"]
    if published["version"]["_cldrVersion"] != "49":
        raise ValueError("The published JSON is not CLDR 49")
    rows = classify(xml_tables(originals["supplementalData.xml"]), published["weekData"])
    if args.output:
        with args.output.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
            writer.writerow(("Round", "Region", "Property", "Target", "Source key", "Value", "Matches"))
            writer.writerows(rows)
    print(f"Four file digests verified; three XML/JSON tables agree; {len(rows)} candidate slots matched.")


if __name__ == "__main__":
    main()
