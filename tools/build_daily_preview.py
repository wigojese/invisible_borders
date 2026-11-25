#!/usr/bin/env python3
"""Generate the finite Daily preview from the pinned CLDR data."""
import argparse
import json

import xml.etree.ElementTree as ET

from stat_rounds import map_editions
from audit_cldr49_source import PUBLIC, SOURCE, checked_bytes

OUTPUT = PUBLIC / "daily_preview_v1.json"
REFERENCE_DATE = "2026-10-22"
# Topic, source key, target, candidate roster, question, interpretation.
QUESTIONS = [
    ("clock", "hour", "h", "US CA MX AU NZ SG IN KR GB FR DE JP",
     "Which places have a 12-hour clock as the preferred regional format in Unicode CLDR 49?",
     "The preferred hour cycle is a regional format default. Language or device preferences can override it."),
    ("paper", "paper", "US-Letter", "US CA MX GB FR DE NZ AU BR GE JP CH",
     "Which places have US Letter as the default paper size in Unicode CLDR 49?",
     "The listed places have a US Letter override. The other eligible regions use the A4 world default when no size is specified."),
    ("currency", "tender", "EUR", "FR DE ES IT CA CH PL SE US GB JP AU",
     "Which places list the euro as tender in Unicode CLDR 49 on the release date?",
     "The source lists currencies with validity dates. A match means the euro is listed as tender on 22 October 2026."),
    ("language", "official", "fr", "FR CA CH GB IT DE ES SE JP GE BR US",
     "Which places does Unicode CLDR 49 mark with official status for French?",
     "This matches the source’s official status for the French language entry at territory level. Usage and population figures are outside the question."),
    ("weekend", "weekendEnd", "sat", "BH EG IL QA KW JO AE JP AU GE FR US",
     "Which places have Saturday as the default end of the weekend in Unicode CLDR 49?",
     "Weekend end is a locale setting. It does not predict a person’s working days."),
    ("clock", "hour", "H", "GE DE JP PL SE CH IN MX US SG AU NZ",
     "Which places have a 24-hour clock as the preferred regional format in Unicode CLDR 49?",
     "CLDR’s regional hour-cycle preference is a display convention. Other formats may still be supported."),
    ("currency", "digits", "0", "JP KR IQ IR AU CA DE GB CH MX BR NZ",
     "Which places does Unicode CLDR 49 list with an active tender currency formatted with zero standard fraction digits?",
     "The check uses the currency’s standard display precision and tender validity on 22 October 2026. Cash rounding and currency subdivisions are separate."),
    ("language", "official", "ar", "AE BH EG IQ JO KW QA SA CH GB IR IN",
     "Which places does Unicode CLDR 49 mark with official status for Arabic?",
     "The exact Arabic language entry must have official status at territory level in the data. This says nothing about individual language use."),
    ("currency", "digits", "3", "BH JO KW QA SA AE US CH GE CA JP KR",
     "Which places does Unicode CLDR 49 list with an active tender currency formatted with three standard fraction digits?",
     "The source sets three standard display digits for qualifying currencies. The check uses tender validity on 22 October 2026."),
    ("language", "official-or-de-facto", "en", "US CA AU NZ SG IN GB FR IT DE JP BR",
     "Which places does Unicode CLDR 49 mark with official or de facto official status for English?",
     "Both named status values qualify for the exact English entry. Regional-only status, speaker counts and individual usage are outside the rule."),
]
SOURCE_FIELDS = {
    "hour": "timeData/hours", "paper": "measurementData/paperSize",
    "tender": "currencyData/region", "digits": "currencyData/fractions and region",
    "official": "territoryInfo/territory/languagePopulation",
    "official-or-de-facto": "territoryInfo/territory/languagePopulation",
    "weekendEnd": "weekData/weekendEnd",
}


def build():
    xml = ET.fromstring(checked_bytes()["supplementalData.xml"])
    metadata = json.loads((SOURCE / "sources.json").read_bytes())
    geo = json.loads((PUBLIC / "natural_earth_50m_pilot.json").read_bytes())
    regions = {item.attrib["type"]: item for item in xml.findall("territoryInfo/territory")}
    currency_regions = {item.attrib["iso3166"]: item for item in xml.findall("currencyData/region")}
    digits = {row.attrib["iso4217"]: row.attrib["digits"] for row in xml.findall("currencyData/fractions/info")}
    table_specs = {
        "hour": ("timeData/hours", "regions", "preferred"),
        "paper": ("measurementData/paperSize", "territories", "type"),
        "weekendEnd": ("weekData/weekendEnd", "territories", "day"),
    }
    tables = {key: {code: row.attrib[value] for row in xml.findall(path)
                    for code in row.attrib[codes].split()}
              for key, (path, codes, value) in table_specs.items()}

    def matches(kind, code, target):
        if kind in tables:
            return tables[kind].get(code, tables[kind]["001"]) == target
        if kind in {"tender", "digits"}:
            current = [row.attrib["iso4217"] for row in currency_regions[code]
                       if row.get("tender") != "false" and
                       row.get("from", "") <= REFERENCE_DATE <= row.get("to", "9999-12-31")]
            if not current:
                raise ValueError(f"No active tender for {code}")
            return target in current if kind == "tender" else any(digits.get(c, digits["DEFAULT"]) == target for c in current)
        statuses = {"official"} if kind == "official" else {"official", "de_facto_official"}
        return any(row.get("type") == target and row.get("officialStatus") in statuses for row in regions[code])

    rounds = []
    for i, (topic, kind, target, roster, prompt, explanation) in enumerate(QUESTIONS, 1):
        eligible = roster.split()
        answers = [c for c in eligible if matches(kind, c, target)]
        if not set(eligible) <= geo["roster"].keys() or len(set(eligible)) != len(eligible):
            raise ValueError(f"Invalid geography for question {i}")
        if not (12 <= len(eligible) <= 16 and 3 <= len(answers) <= 9 and len(eligible) - len(answers) >= 3):
            raise ValueError(f"Invalid balance for question {i}: {answers}")
        rounds.append({
            "id": f"ib-daily-preview-{i:03d}-v1", "topic": topic, "prompt": prompt,
            "eligible": eligible, "answers": answers,
            "editorial": {
                "revealHeadline": {"clock": "A clock has more than one format.", "paper": "Paper has borders too.",
                                   "currency": "Money has its own map.", "language": "Official languages cross borders.",
                                   "weekend": "The weekend ends on different days."}[topic],
                "explanation": explanation,
                "scopeNotice": f"Only the {len(eligible)} candidates in this round are scored.",
                "uncertaintyLabel": "Source-backed preview content. Independent editorial review is pending.",
                "provenance": {"title": f"Unicode CLDR 49 — {SOURCE_FIELDS[kind]}",
                               "publisher": "Unicode, Inc.", "version": "CLDR 49",
                               "releaseDate": metadata["released"], "url": metadata["files"]["supplementalData.xml"]["url"]},
            },
        })
    editions = [
        {"day": "2026-11-24", "id": "cldr49-stage11-editorial-pilot-001",
         "roundIds": [item["id"] for item in geo["pilots"]]},
        {"day": "2026-11-25", "id": "ib-preview-2026-11-25-v1", "roundIds": [r["id"] for r in rounds[:5]]},
        {"day": "2026-11-26", "id": "ib-preview-2026-11-26-v1", "roundIds": [r["id"] for r in rounds[5:]]},
    ]
    fields, new_rounds = map_editions(geo["roster"])
    return {"legacyEditions": editions, "format": "invisible-borders/daily-preview/v1", "editions": fields, "rounds": rounds + new_rounds}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    manifest = build()
    encoded = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()
    if args.check:
        if OUTPUT.read_bytes() != encoded:
            raise SystemExit("Daily manifest differs from the pinned source and question definitions")
    else:
        OUTPUT.write_bytes(encoded)
    print(f"{len(manifest['editions'])} dated editions, {sum(len(e['roundIds']) for e in manifest['editions'])} statistical questions")
