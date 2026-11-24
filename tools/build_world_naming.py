"""Reproduce the worldwide timed naming bank from the archived country and CLDR data."""
import argparse
from datetime import date, timedelta
import gzip
import hashlib
import json
import xml.etree.ElementTree as ET

from field_editions import DAYS, SOURCE, DIGEST, field_value, checked_bytes

OUTPUT = SOURCE.parents[2] / "src/game/worldNaming.json"


def build():
    raw = gzip.decompress(SOURCE.read_bytes())
    assert hashlib.sha256(raw).hexdigest() == DIGEST
    rows = [c for c in json.loads(raw) if c["unMember"] or c["cca2"] in {"VA","PS","TW","XK"}]
    assert len(rows) == 197
    xml = ET.fromstring(checked_bytes()["supplementalData.xml"])
    languages = {r.get("type"): [v.get("type") for v in r if v.get("officialStatus") in {"official","de_facto_official"}]
                 for r in xml.findall("territoryInfo/territory")}
    geo = json.loads((SOURCE.parents[2] / "public/data/geo/natural_earth_50m_pilot.json").read_bytes())
    features = {r["id"] for r in geo["features"]}
    special_ids = {"XK":"KOS","PS":"PSX","SS":"SDS"}
    countries = {}
    for row in rows:
        code = row["cca2"]
        names = [row["name"]["official"], *row["altSpellings"]]
        aliases = sorted({n for n in names if len(n)>2 and n != row["name"]["common"]})
        if code in {"US","GB"}:
            aliases += ["US","USA","U.S.A."] if code == "US" else ["UK"]
        feature = geo["roster"].get(code, {}).get("featureId", special_ids.get(code,row["cca3"]))
        assert feature in features
        countries[code] = dict(name=row["name"]["common"], aliases=aliases, feature=feature,
                               small=row["area"] < 2000)
    assert len({r["feature"] for r in countries.values()}) == len(countries)
    editions = []
    for index, puzzles in enumerate(DAYS):
        rounds = []
        for field, prompt, matches in puzzles:
            answers = []
            for row in rows:
                code = row["cca2"]
                if field == "languages":
                    values = [languages.get(code, [])]
                elif field == "capital":
                    values = row["capital"]
                elif field == "currency":
                    values = [f"{c} — {v['name']}" for c,v in row["currencies"].items()]
                elif field == "borders" and code == "LK":
                    # The Palk Strait separates Sri Lanka and India. Drop the snapshot's maritime entry.
                    values = [[]]
                else:
                    values = [field_value(row, field)]
                if "France in Europe" in prompt and row["region"] != "Europe":
                    continue
                if any(matches(v) for v in values):
                    answers.append(code)
            assert answers and len(answers) == len(set(answers))
            rounds.append(dict(prompt=prompt, field=field, answers=sorted(answers)))
        editions.append(dict(day=str(date(2026,11,24)+timedelta(days=index)), rounds=rounds))
    return dict(countries=countries, editions=editions)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    encoded = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        assert OUTPUT.read_text() == encoded, "Naming bank needs regeneration"
    else:
        OUTPUT.write_text(encoded)
