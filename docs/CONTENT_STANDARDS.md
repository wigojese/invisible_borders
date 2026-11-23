# Stage 3 — Editorial rules, reliability and corrections

**Audience:** mobile-first 13+ casual players. All content must be interesting without pretending uncertainties are factual boundaries. **Do not generalise culture from language/locale data.**

## 1. The four editorial tests

1. **Definable:** a single proposition with clear unit, release or as-of date, and objectively classifiable answer for each eligible location.
2. **Defensible:** attributable source with machine-readable entries or reproducible documented methodology; compatible terms of use and distribution licence.
3. **Playable:** 12–16 selectable geographic units; 3–9 verified positives; at least three verified negatives; a short, interesting reveal; no visually impossible tiny targets without accessible list.
4. **Honest:** prompt, map and explanation say what evidence actually shows. Calendar preference ≠ legal work week; survey prevalence ≠ all residents; one time-zone point ≠ whole national territory.

## 2. Grade policy

- **A — content verified for editorial pilot:** accessible pinned source, exact answer codes checked and correct formulation. Still needs future map join + independent ingestion/second review before production.
- **B — promising, research needed:** enough information to investigate but roster/geometry, code extraction, licence, date or editorial distinction is unverified.
- **C — reject current framing:** intrinsic mismatch with reliable data, unfair scoring, absence of adequate positives, or essentialist/unsupported assertion. May be redesigned as a new candidate, never treated as A automatically.

**Only A content proceeds to later integration review. A doesn't mean the question is live.**

## 3. Twelve question candidates reviewed, 2026-11-23

| ID | Candidate question, accurately scoped | Grade | Reason / next action |
|---|---|---|---|
| 01 | Which shown regions have Sunday as CLDR 49 calendar-display first day? | **A** | 16-region verified roster, 8 true; pilot 001 |
| 02 | Which shown regions have Saturday as CLDR 49 calendar-display first day? | **A** | 16-region verified roster, 8 true; pilot 002 |
| 03 | Which shown regions have Friday as CLDR 49 weekend start? | **A** | 16-region verified roster, 8 true; pilot 003, fallback documented |
| 04 | Which shown regions have Monday as CLDR 49 calendar-display first day? | B | Confirm a **distinct, interesting** roster; overlap/redundancy risk with 01/02 |
| 05 | Where does the default CLDR 49 weekend start on Saturday? | B | Need explicit negative roster and audit missing-key `001` fallback |
| 06 | Where does the first calendar week require at least 4 new-year days in CLDR 49? | B | `minDays=4` available; explain the calendar calculation clearly |
| 07 | Which shown regions use CLDR 49 `minDays=1`? | B | Must distinguish explicit `1` and `001` fallback; validate selection mix |
| 08 | Where does the default CLDR 49 weekend end on Saturday? | B | `weekendEnd` available; roster and exception crosswalk still needed |
| 09 | Which territories have a locality with a UTC offset ending in :30 or :45 at a fixed instant? | B | Needs IANA tzdb 2026f extraction + correct subnational meaning + geometry |
| 10 | Which countries have Friday as the default CLDR 49 first calendar day? | **C** | Rare case (Maldives), fails 3–9 positive-answer rule for country roster; reformulate outside pilot |
| 11 | Where do *all people* start the week on Sunday? | **C** | Unverifiable universal human claim; CLDR default is not observational evidence |
| 12 | Which entire countries have exactly one uniform UTC offset at all times? | **C** | Unstable broad phrasing with regional, DST and overseas exceptions; too easy to misclassify |

**Outcome:** 3 A, 6 B, 3 C. There is **not enough verified content yet** to publish five daily rounds.

## 4. Pilot source and roster selection

- The three A questions rely on a single authoritative **CLDR 49.0.0** dataset. This gives a coherent pilot, **not** three independent sources. Future seasons must introduce independently researched categories and rhythms, or the game will feel like repeated calendar trivia.
- Each round specifies **"According to Unicode CLDR 49"** and only scores marked locations.
- Source-derived country codes are given in `data/pilots/three_pilot_questions.json`; **never** derive the answer from illustration colour, place-name substring, LLM guesses or a map library's display name.
- Roster was editorially constructed to contain 8 verified positives and 8 verified negatives. It is not a random representative sample of the world. Don't interpret round proportions as global prevalence statistics.
- Source values are manually transcribed for the pilot. A later source ingest must fetch the official tagged dataset and compute a SHA256 before claiming full data-integrity verification.

## 5. Data uncertainty vocabulary

- `authoritative-dataset-default`: source says what a locale-setting default is, not what residents do.
- `jurisdictional-as-of`: policy/rule with explicit date, coverage and exceptions.
- `sampled-uncertain`: measured prevalence with sample frame and uncertainty statement.
- `modelled-physical`: estimate from spatial data with resolution/time/caveat.
- `unresolved`: no binary classification possible; **not eligible** for scoring.

Use non-colour hatching/labels for TP/FP/FN. Overlay source attribution and the coverage note on the reveal, with a full citation accessible for every question.

## 6. Two-person editorial workflow (before release)

1. **Researcher:** propose question, source, exact version and 16-geo roster, plus evidence map with all unknowns.
2. **Factual reviewer:** inspect the **actual pinned official data**, check each of 16 entries (including inherited defaults), record reviewer/date and any disagreement.
3. **Map reviewer:** verify CLDR code ↔ Natural Earth feature mapping, separate polygon parts, disputed/overseas cases, labels, and keyboard/text-list parity.
4. **Copy editor:** check that prompt and reveal do not overclaim source meaning; ensure compelling accessible microcopy.
5. **Game reviewer:** verify positives 3–9, negatives ≥3, obvious exploit attempts, no hidden source cues and no repeated same-answer rounds.
6. **Publisher:** freeze versioned fixture and manifest; include corrections contact or mechanism, issue ID, changelog and non-retroactive Daily handling.

**Correction procedure:** remove/disable a demonstrably wrong unpublished round; for a published round, record what changed, whether its data snapshot was wrong or subsequently updated, how scores are affected, and show a dated correction on the archived atlas plate. Never silently change a day's correct answer after launch.

## 7. Checkpoints still open

- Full independently downloaded source digest; source-to-map crosswalk; official geographic shapes; independent reviewer; two more A rounds; user-approved Stage 4 visual explorations.
- No project backend, monetisation, gameplay changes, production code, or art mockups are authorised by this research stage.
