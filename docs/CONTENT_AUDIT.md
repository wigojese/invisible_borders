# Invisible Borders — Stage 13 Content and Geographic Audit

**Audit date:** 2026-11-23  
**Scope:** Fixed five-question CLDR 49 research pilot, legacy geography, answer provenance, editorial accuracy.  
**Verdict:** **CONTENT-PILOT PASS / PUBLICATION SIGN-OFF BLOCKED**. The question-answer fixture agrees with a separately transcribed set of rules from the official release-49 XML for all 80 eligible answer slots; this is **not** a raw-source SHA256 audit or a second independent human editorial review.

## Evidence reviewed

1. Official, version-pinned Unicode CLDR release-49 XML: <https://raw.githubusercontent.com/unicode-org/cldr/release-49/common/supplemental/supplementalData.xml> (`<weekData>`, approximately lines 4501–4579). Calendar first-day, min-days, and weekend-start instructions including the `001` fallback.
2. Pinned published JSON representation: <https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json>. The link resolves on the web; a raw local download and digest **failed due DNS/network restrictions**, so no downloaded upstream artifact is claimed.
3. Actual game data: `public/data/geo/stage11_five_rounds.json`, `public/data/geo/stage11_reveal_copy.json`.
4. Independent audit script and per-slot output: `tools/stage13_content_qa.py`, `design/stage13/content_crosscheck.json`. **Independent from the game answer array in its reference-set construction, but written by the same project reviewer.**
5. Natural Earth 1:50m v5.1.1 catalogue: <https://www.naturalearthdata.com/downloads/50m-cultural-vectors/>. Its country/map-unit differences and de facto boundary policy are material to future production crosswalk.

## Five-question audit

| Round | Exact question property | Source rule | Positives / 16 | Audit result | Editorial risk |
|---|---|---|---:|---|---|
| `ib-cldr49-001` | Sunday is default first day *shown on a calendar* | `firstDay=sun` | 8 | **16/16 matched** | Locale display preference is not the work-week start; GB alternative variant exists but primary `firstDay=mon` is scored. |
| `ib-cldr49-002` | Saturday is default first day *shown on a calendar* | `firstDay=sat` | 8 | **16/16 matched** | Source values should not be presented as a universal personal practice. |
| `ib-cldr49-003` | Friday is recorded default weekend start | `weekendStart=fri` | 8 | **16/16 matched** | India has Sunday, Afghanistan Thursday, and most other omitted regions inherit Saturday—never infer an observed day off. |
| `ib-cldr49-004` | First numbered calendar week requires ≥4 days in new year | `minDays=4` | 8 | **16/16 matched** | Calendar *week-numbering* setting, not a law or festival; `001=1` fallback checked. |
| `ib-cldr49-005` | Saturday is recorded default weekend start | `weekendStart=sat` (inherits `001`) | 8 | **16/16 matched** | Week**end** start is not the start of the calendar week. Copy defect corrected in this stage. |

**Total:** **80/80** reference-value classifications match current fixtures, with exactly 8 true and 8 false choices per round. No game answers were changed. This verifies *the transcribed reference interpretation*, **not** that a separate editor independently reviewed or signed the original data.

### Factual correction made in Stage 13

Round 5 previously said: “Saturday-first here is the CLDR calendar-display default, not a national law.” That wording conflated the `weekendStart` property with `firstDay`. It now reads:

> Saturday is the CLDR default weekend-start day for these places. This is not a statement about the first calendar day, a legal requirement, or everyone’s work schedule.

Updated in the canonical editorial JSON and both Stage 11 and Stage 12 standalone review HTML files, plus a correction preserved in the Stage 12 preview builder. The 72-check previous browser regression still passes after the change. Provenance metadata for rounds 4–5 now explicitly records that only a manual reference-value comparison—not downloaded-file integrity or independent sign-off—has occurred.

## Geography audit (separate from factual country classifications)

- Current renderer uses a **coarser, legacy Natural Earth test fixture**, not the owner-approved **Natural Earth 1:50m v5.1.1**.
- Current bundle: **177** SVG country features, **32** distinct candidate codes across five rounds, **30** candidate polygon mappings and **2** point fallback markers (`SG` Singapore and `BH` Bahrain).
- Prior automated structural geometry audit: **584/584 checks passed**. New Stage 13 checks ensure that every one of the 80 question slots has a roster entry, and each designated polygon code resolves in the *legacy* feature set. This is a mapping-consistency check, not an official geometry audit.
- Not yet reviewed authoritatively: de facto/de jure boundaries, multipolygons, islands, overseas territories, Natural Earth map units, small-country interactive targets, data provenance hash, and all official `1:50m` features. `Israeli/Palestinian` and other dispute-sensitive cases need explicit display and policy review before any public map.
- Area does **not** affect a game's score. Each eligible place counts once. The polygon is a selection hit target, not a denominator in the score formula.

## Publication decisions still required

1. Obtain the **original version-pinned CLDR 49 data bytes** and record SHA256; independently replay extraction for each property including `001` fallback and variant handling.
2. Obtain **second-editor sign-off** for all five rounds, not only the two newer ones; archive reviewer, date, code-level checklist and disagreement resolution.
3. Replace the map fixture with official Natural Earth 1:50m v5.1.1, freeze SHA256, complete region/geometry crosswalk and dispute policy.
4. Add **more than five varied questions** from independently researched categories and implement a real daily-edition schedule. Repeating the identical five calendar/weekend questions is not a public Daily.
5. For future topics (language, culture, rituals), use a data model suited to prevalence/uncertainty and do **not** convert a heterogeneous surveyed population into a hard binary cultural statement.

**Content release status:** **BLOCKED**. Pilot playtesting with explicit disclaimers is appropriate; public answer certification is not.

[Step 4](RELEASE_STEP_4_CLDR.md) records the later raw-source ingestion and replay of this historical pilot audit.
