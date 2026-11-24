"""Build the ten full-map editions from the archived Countries snapshot."""
from datetime import date, timedelta
import gzip
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET

from audit_cldr49_source import SOURCE as CLDR_SOURCE, checked_bytes

SOURCE = Path(__file__).resolve().parents[1] / "data/countries/countries.json.gz"
REVISION = "5d15c0ff8c87ef2f1f8e944093522d4b2de2dd5b"
URL = f"https://github.com/mledoze/countries/blob/{REVISION}/countries.json"
DIGEST = "c48c0d479fc71799c8f5b1b1a6eee4a4a6a86f626c29b9db62b542bf1b8d8741"

# Each entry specifies the field shown in the reveal and a rule on that field.
# Country and capital spellings, borders, and classifications follow the snapshot.
DAYS = [
    [
        ("borders", "Which places have no listed land neighbours?", lambda v: not v),
        ("capital", "Which capitals begin with B?", lambda v: v.startswith("B")),
        ("currency", "Where could you spend a currency called a dollar?", lambda v: "dollar" in v.lower()),
        ("area", "Which places cover more than 5,000,000 km² (about 1,930,511 mi²)?", lambda v: v > 5_000_000),
        ("languages", "Where does CLDR list French as official or de facto official?", lambda v: "fr" in v),
    ], [
        ("landlocked", "Which places are landlocked?", bool),
        ("currency", "Where is the euro a listed currency?", lambda v: "Euro" in v),
        ("capital", "Which capitals have two or more words in their English name?", lambda v: " " in v),
        ("subregion", "Which places belong to Eastern Asia?", lambda v: v == "Eastern Asia"),
        ("calling", "Which international calling codes begin with +9?", lambda v: v.startswith("+9")),
    ], [
        ("languages", "Where does CLDR list Portuguese with official status?", lambda v: "pt" in v),
        ("borders", "Which places list a land border with China?", lambda v: "CHN" in v),
        ("area", "Which places would fit inside 20,000 km² (about 7,722 mi²)?", lambda v: v < 20_000),
        ("capital", "Which capitals end in the letter A?", lambda v: v.lower().endswith("a")),
        ("currency", "Where is the currency called a dinar?", lambda v: "dinar" in v.lower()),
    ], [
        ("region", "Which places belong to the Americas?", lambda v: v == "Americas"),
        ("calling", "Which international calling codes begin with +4?", lambda v: v.startswith("+4")),
        ("languages", "Where does CLDR list German as official or de facto official?", lambda v: "de" in v),
        ("borders", "Which places share a land border with Austria?", lambda v: "AUT" in v),
        ("official", "Which formal English country names contain the word Kingdom?", lambda v: "Kingdom" in v),
    ], [
        ("capital", "Which capital names have exactly four letters?", lambda v: len(v) == 4),
        ("subregion", "Which places belong to Western Asia?", lambda v: v == "Western Asia"),
        ("currency", "Where is the currency called a rial or riyal?", lambda v: any(s in v.lower() for s in ("rial", "riyal"))),
        ("borders", "Which places share a land border with Saudi Arabia?", lambda v: "SAU" in v),
        ("area", "Which places measure 1–2 million km² (about 386,102–772,204 mi²)?", lambda v: 1_000_000 < v < 2_000_000),
    ], [
        ("languages", "Where does CLDR list Spanish as official or de facto official?", lambda v: "es" in v),
        ("latitude", "Which country reference points lie south of the equator?", lambda v: v < 0),
        ("borders", "Which places list at least eight land neighbours?", lambda v: len(v) >= 8),
        ("calling", "Which international calling codes begin with +8?", lambda v: v.startswith("+8")),
        ("capital", "Which capital names end in N?", lambda v: v.endswith("n")),
    ], [
        ("currency", "Where is the currency called a pound?", lambda v: "pound" in v.lower()),
        ("area", "Which places cover between 30,000 and 100,000 km² (about 11,583–38,610 mi²)?", lambda v: 30_000 < v < 100_000),
        ("languages", "Where does CLDR list at least three official or de facto official languages?", lambda v: len(v) >= 3),
        ("borders", "Which places share a land border with Germany?", lambda v: "DEU" in v),
        ("capital", "Which capitals begin with a vowel?", lambda v: v[0] in "AEIOU"),
    ], [
        ("calling", "Which international calling codes begin with +6?", lambda v: v.startswith("+6")),
        ("subregion", "Which places belong to Southern Asia?", lambda v: v == "Southern Asia"),
        ("borders", "Which places have exactly two listed land neighbours?", lambda v: len(v) == 2),
        ("official", "Which formal English names contain the word United?", lambda v: "United" in v),
        ("capital", "Which capital names contain the letter W?", lambda v: "w" in v.lower()),
    ], [
        ("languages", "Where does CLDR list English as official or de facto official?", lambda v: "en" in v),
        ("longitude", "Which country reference points lie east of 100°E?", lambda v: v > 100),
        ("currency", "Where does the currency code start with the letter I?", lambda v: v.startswith("I")),
        ("borders", "Which places list a land border with Iraq?", lambda v: "IRQ" in v),
        ("capital", "Which capital names have exactly five letters?", lambda v: len(v) == 5),
    ], [
        ("area", "Which places cover between 300,000 and 500,000 km² (about 115,831–193,051 mi²)?", lambda v: 300_000 < v < 500_000),
        ("calling", "Which international calling codes begin with +3?", lambda v: v.startswith("+3")),
        ("region", "Which places belong to Oceania?", lambda v: v == "Oceania"),
        ("borders", "Which places have a land border with France in Europe?", lambda v: "FRA" in v),
        ("capital", "Which capital names end with the letter O?", lambda v: v.endswith("o")),
    ],
]

def field_value(row, field):
    if field == "currency":
        return ", ".join(f"{code} — {data['name']}" for code, data in row["currencies"].items())
    if field == "capital":
        capital, = row["capital"]
        return capital
    if field == "calling":
        root = row["idd"]["root"]
        suffixes = row["idd"]["suffixes"]
        return root + suffixes[0] if len(suffixes) == 1 else root
    if field == "official":
        return row["name"]["official"]
    if field in ("latitude", "longitude"):
        return row["latlng"][0 if field == "latitude" else 1]
    return row[field]


def build_fields(roster):
    raw = gzip.decompress(SOURCE.read_bytes())
    if hashlib.sha256(raw).hexdigest() != DIGEST:
        raise ValueError("Countries snapshot checksum mismatch")
    countries = {r["cca2"]: r for r in json.loads(raw)}
    border_names = {r["cca3"]: r["name"]["common"] for r in countries.values()}
    language_names = {"ar":"Arabic","de":"German","en":"English","es":"Spanish","fr":"French",
                      "gsw":"Swiss German","hi":"Hindi","it":"Italian","mi":"Māori","ms":"Malay",
                      "pt":"Portuguese","ta":"Tamil","zh":"Chinese"}
    xml = ET.fromstring(checked_bytes()["supplementalData.xml"])
    cldr = json.loads((CLDR_SOURCE / "sources.json").read_bytes())
    languages = {row.get("type"): [entry.get("type") for entry in row
                 if entry.get("officialStatus") in {"official", "de_facto_official"}]
                 for row in xml.findall("territoryInfo/territory")}
    codes = sorted(roster)
    editions, rounds = [], []
    for index, puzzles in enumerate(DAYS):
        day = (date(2026, 11, 24) + timedelta(days=index)).isoformat()
        ids = []
        for number, (field, prompt, matches) in enumerate(puzzles, 1):
            values = {code: (languages[code] if field == "languages" else field_value(countries[code], field)) for code in codes}
            answers = [code for code, value in values.items() if matches(value)]
            if not 1 <= len(answers) <= len(codes) - 4:
                raise ValueError(f"Unplayable prompt: {prompt} ({answers})")
            identity = f"field-{day}-{number}-v1"
            ids.append(identity)
            examples = []
            for code in answers:
                value = values[code]
                if isinstance(value, list):
                    names = language_names if field == "languages" else border_names
                    value = ", ".join(names[item] for item in value) or "no land neighbours"
                elif field == "area":
                    value = f"{value:,} km² (about {value / 2.589988110336:,.0f} mi²)"
                elif field == "landlocked":
                    value = "landlocked"
                examples.append(f"{roster[code]['name']} ({value})")
            source = dict(title="Countries database (ODbL 1.0)", publisher="mledoze/countries contributors",
                          version=REVISION[:10], releaseDate="2026-11-17", url=URL)
            if field == "languages":
                source = dict(title="Unicode CLDR 49 — territory language status", publisher="Unicode, Inc.",
                              version="CLDR 49", releaseDate=cldr["released"], url=cldr["files"]["supplementalData.xml"]["url"])
            rounds.append(dict(id=identity, topic=field, prompt=prompt, eligible=codes, answers=answers, editorial={
                "revealHeadline": "On this map", "explanation": "; ".join(examples) + ".",
                "scopeNotice": "Matches are scored across the 32 playable countries.",
                "uncertaintyLabel": "Country records follow the dated source snapshot. Independent editorial review is pending.",
                "provenance": source,
            }))
        editions.append(dict(day=day, id=f"field-{day}-v1", roundIds=ids))
    return editions, rounds
