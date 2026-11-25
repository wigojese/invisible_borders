"""Reproduce the worldwide timed naming bank from the archived country and CLDR data."""
import argparse
import gzip
import hashlib
import json

from field_editions import SOURCE, DIGEST
from stat_rounds import editions_for

OUTPUT = SOURCE.parents[2] / "src/game/worldNaming.json"


def build():
    raw = gzip.decompress(SOURCE.read_bytes())
    assert hashlib.sha256(raw).hexdigest() == DIGEST
    rows = [c for c in json.loads(raw) if c["unMember"] or c["cca2"] in {"VA","PS","TW","XK"}]
    assert len(rows) == 197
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
    return dict(countries=countries, editions=editions_for(countries))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    encoded = json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    if args.check:
        assert OUTPUT.read_text() == encoded, "Naming bank needs regeneration"
    else:
        OUTPUT.write_text(encoded)
