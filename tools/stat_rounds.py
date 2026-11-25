"""Generate both geography modes from archived World Development Indicators observations."""
from datetime import date, timedelta
import json
from pathlib import Path

SNAPSHOT = Path(__file__).resolve().parents[1] / "data/statistics/world-bank.json"


def editions_for(codes):
    stats = json.loads(SNAPSHOT.read_text())
    assert len(stats) == len({s["indicator"] for s in stats}) == 50
    editions = []
    for index in range(10):
        day = str(date(2026, 11, 24) + timedelta(days=index))
        rounds = []
        for s in stats[index*5:index*5+5]:
            values = {code: value for code, value in s["values"].items() if code in codes}
            answers = sorted(code for code, value in values.items() if value > s["threshold"])
            assert answers and len(values) - len(answers) >= 3
            rounds.append(dict(prompt=f'{s["year"]} · {s["prompt"]}', field=s["indicator"], answers=answers,
                               values=values, unit=s["unit"], year=s["year"], title=s["title"],
                               source="https://data.worldbank.org/indicator/"+s["indicator"]))
        editions.append(dict(day=day, rounds=rounds))
    return editions


def map_editions(roster):
    schedule, rounds = [], []
    for edition in editions_for(roster):
        ids = []
        for i, r in enumerate(edition["rounds"], 1):
            key = f'field-stats-{edition["day"]}-{i}-v1'
            ids.append(key)
            examples = [f'{roster[c]["name"]}: {r["values"][c]:,.2f} {r["unit"]}' for c in r["answers"]]
            rounds.append(dict(id=key, topic=r["field"], prompt=r["prompt"], eligible=sorted(r["values"]),
                               answers=r["answers"], editorial=dict(revealHeadline=r["title"],
                               explanation=" · ".join(examples), scopeNotice="Only countries with reported observations are scored.",
                               uncertaintyLabel="Thresholds use the unrounded observations in the archived dataset.",
                               provenance=dict(title=r["title"], publisher="World Bank, World Development Indicators",
                                               version=str(r["year"]), url=r["source"], releaseDate=str(r["year"])))))
        schedule.append(dict(day=edition["day"],id=f'field-stats-{edition["day"]}-v1',roundIds=ids))
    return schedule, rounds
