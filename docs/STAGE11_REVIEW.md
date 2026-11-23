# Invisible Borders — Stage 11: Local Daily-Five and Personal Atlas

**Date:** 2026-11-23  
**Status:** Complete for owner review; **not approved**. Stages 0–10 approved. Stage 12 remains locked.  
**Visual identity:** Direction C / C1 Ink Riot, approved.  
**User instruction carried forward:** Official Natural Earth 1:50m integration, geographic crosswalk audit, npm production build, independent source review, and two additional verified rounds must remain requirements. Nothing in Stage 11 implies the first four are complete, and the additional two are *source-inspected candidates*, not independently signed-off releases.

## Deliverables and exact files

1. `public/data/geo/stage11_five_rounds.json` — five round content fixture with 16 selectable places and eight positives each, 32 distinct roster codes in the aggregate, real legacy map geometry for 30 and marker fallbacks for two.
2. `public/data/geo/stage11_reveal_copy.json` — source-specific explanation, limitations, provenance for all five.
3. `data/pilots/stage11_five_round_editorial_manifest.json` — source values for the two new rounds, reproducible editorial assertions, and release blockers.
4. `src/game/daily.ts` — local date checkpoint, original reducer-based state restoration, corrupt-state rejection, local personal atlas. No server or accounts.
5. `src/geography/GeoLab.tsx` — five-round flow, round resumption, result freezing, saved status, unsaved practice replay, atlas link.
6. `src/app/App.tsx` — personal atlas page renders local five-round score plates without providing unrevealed answers.
7. `src/geography/stage11Daily.css` — C1 display system for status and atlas plates.
8. `INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html` — self-contained UX preview generated from the same TypeScript engine and checkpoint module. **Not** a compiled React/Vite build.
9. `tools/` — content checks, scoring/restore checks, preview builder, browser E2E simulation, visual screenshots.

## Five questions and editorial status

| Round | Question field | 16-place scoring set | Research method | Status |
|---|---|---|---|---|
| 1 | Sunday first calendar-display day | 8 match / 8 not | Stage 3 CLDR 49 roster | Source-inspected pilot |
| 2 | Saturday first calendar-display day | 8 / 8 | Stage 3 CLDR 49 roster | Source-inspected pilot |
| 3 | Friday default weekend start | 8 / 8 | Stage 3 CLDR 49 roster | Source-inspected pilot |
| 4 | Minimum four days needed to count Week 1 | 8 / 8 | CLDR 49 `weekData.minDays`: explicit `4` vs `001=1`; US explicit `1` | **New, manually checked, second review pending** |
| 5 | Default weekend starts Saturday | 8 / 8 | CLDR 49 `weekData.weekendStart`: inherited `001=sat`; exceptions Fri, Sun, Thu | **New, manually checked, second review pending** |

The two new rosters were checked against the **public Unicode CLDR 49 tag**:

- https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json — `minDays` early lines, `weekendStart` after the `firstDay` block.
- https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data — definition and inheritance of week-data fields.

**New round 4 positives:** DE, FR, GB, IT, ES, SE, CH, PL. **Negatives:** US, CA, AU, NZ, BR, IN, JP, GE. Seven of the eight negative territories inherit `001=1`; the United States has an explicit `1`.

**New round 5 positives:** US, CA, FR, DE, JP, GE, AE, AU (all inherit Saturday as the CLDR default). **Negatives:** BH, EG, IL, IQ, IR, JO (all explicit Friday); IN (explicit Sunday), AF (explicit Thursday).

**Honest limitations:** CLDR software locale defaults do not establish universal social practice, employment law, or how every resident uses calendars. The two new rounds are not two new independent evidence sources; all five questions still rely on a single dataset. The source's raw bytes could not be downloaded in the code workspace, so **there is no authenticated SHA256 of the original tagged source** and **there is no independent human editorial sign-off**. These rounds are not release-certified.

## Local Daily-five behaviour

- Five rounds with the exact approved F₀.₇ baseline-adjusted score; 5,000 possible points.
- Lock and skip are irreversible; each result stays frozen through refresh and navigation.
- Progress is stored locally under a date and versioned edition identifier; continuation rebuilds the game state by replaying validated actions through the scoring reducer rather than trusting localStorage scores.
- Completed results append a dated five-row plate to the local personal atlas (up to 45 recent plates), once per date.
- Practice replay is expressly **unsaved**; it neither erases nor overwrites the completed local result.
- Corrupt or mismatched checkpoints fall back to a new test rather than displaying invented results. Existing atlas pages survive checkpoint corruption.
- Data do not sync across browsers or devices, and may disappear when local storage is cleared, blocked, or full.
- Browser local clock is the date authority, **not server time**. The **same five research questions repeat on later local dates**. No rotating production Daily schedule, anti-cheat protection, shared global puzzle, or leaderboard exists.

## Verification — truth in testing

- `python tools/stage11_content_checks.py`: all fixture and map-join structural assertions passed (internal only, not independent research).
- `node tools/stage11_persistence_check.cjs`: 20 tests of the TypeScript daily module and deterministic reducer in a **simulated storage environment**, including illegal codes, duplicates, malformed records, date mismatch and preserving atlas after a corrupted progress record.
- `python tools/stage11_browser_checks.py`: **47/47** interactive checks in headless Chromium, with a **window.name-backed localStorage polyfill** because browser navigation to local URLs is blocked by this environment. Testing covers round completion, refresh simulation, keyboard/mouse selection, locking, replay, skip, atlas creation, and 320–1440px layouts.
- `node` global TypeScript transpiler: source `.ts/.tsx` **syntax** checked; this is not a full `tsc -b` typecheck.
- Visual review: see `design/stage11/previews/stage11_round1_390.png`, `stage11_summary_example_390.png`, and `stage11_atlas_example_390.png`.

**Not verified:** Actual browser-origin localStorage across true page navigation and site reloads; compiled React runtime; npm dependency installation; Vite production build; real smartphones, screen readers, performance budgets, legal/disputed geography, license audit, full official source digest.

## Stage 11 design critique

**Strong:** Complete five-step loop, C1 graphic continuity, evidence-specific reveals, clear local-state behavior, meaningful atlas reward, no spoiler leaks in atlas before completion.

**Weak:** All five questions concern closely related calendar settings; launch should diversify topics. The atlas currently stores only score metadata, not illustrated micro-maps or rich historical context. On narrow screens, dense map outlines demand a clear candidate list. Custom painterly illustration remains below the richness of the approved visual references. F₀.₇ can still score a single right pick as zero; changing the approved formula requires user decision.

**UX priorities next:** hand-authored typography, image textures, distinctive category art, motion reveal choreography; contrast and screen-reader testing; actual compiled app screenshot parity; more engaging variation in daily content after editorial verification.

## Mandatory unresolved release gates

1. Download and verify official Natural Earth **1:50m v5.1.1** geometry, record upstream release/hash and permitted attribution/usage; replace legacy low-resolution preview data.
2. Audit the full **CLDR region code ↔ actual geographic polygon crosswalk**, including multipart polygons, tiny islands, overseas areas and disputed territory treatment.
3. Perform a successful **npm dependency install, lockfile verification, TypeScript typecheck, Vite production build and compiled React E2E**.
4. Independently download the **original pinned Unicode CLDR 49** data; checksum raw bytes, generate answer rosters automatically, obtain independent reviewer sign-off on all five rounds.
5. Test physical mobile devices and screen readers; comprehensive final accessibility/performance QA.
6. Build a genuinely rotating, diverse, source-backed Daily question bank before public release; this five-round pilot repeats its questions on future dates.

## Stage 11 approval question

**Do you approve the five-round local progress and personal-atlas UX as a pre-release baseline, with the official map, crosswalk, production build, and independent content review still mandatory?**

`APPROVE STAGE 11` unlocks Stage 12 (original art and motion); `REVISE STAGE 11: ...` requests revisions and keeps Stage 12 locked. **Stop until explicit approval.**
