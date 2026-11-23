# Invisible Borders — Stage 10 Scoring and Answer Reveal Review

**Status:** Delivered to owner for review; Stage 10 **NOT APPROVED**. Stage 9 interaction baseline explicitly approved; Stage 9 geography and npm blockers intentionally carried forward. Stage 11 locked.

**Run the immediate demonstration:** `INVISIBLE_BORDERS_STAGE_10_OFFLINE_PLAYABLE.html` (standalone and repeatable, no installation).

## Scope actually completed

- `src/game/engine.ts`: pure typed scoring, input validation, immutable round results, strict state transitions; same engine transpiled into the HTML parity demonstration.
- `src/geography/GeoLab.tsx`: React integration with the preexisting interactive SVG map. SELECT/MOVE, zoom, pan, Undo, Clear and accessible roster remain. New `LOCK THE MAP`, `SKIP`, answer reveal, sourced insight, NEXT and three-round summary.
- `src/geography/stage10Reveal.css`: C1 Ink Riot reveal and score styling. Correct, extra and missed evidence uses colours **plus** patterns and text: green hit / red diagonal crosshatch extra / yellow dots missed.
- `public/data/geo/stage10_reveal_copy.json`: editorial text and provenance copied from the approved Stage 3 pilot records. Existing geo roster/answer codes remain unmodified.
- Three actual Stage 3 research pilots: Sunday-first, Saturday-first, and Friday-weekend-start according to **Unicode CLDR 49**. The content is **not** a five-round Daily and has no persistence, leaderboard or account.

## Mathematical scoring contract — approved Stage 2

For a round with `N` eligible, `K` positive, `TP` true claims, `FP` extra claims, `FN=K−TP`:

- `F = 149 TP / (149 TP + 49 FN + 100 FP)` (integer representation of F₀.₇)
- `F_all = 149 K / (49 K + 100 N)` (the blind all-select baseline)
- `score = clamp(roundHalfUp(1000 × max(0, (F − F_all)/(1−F_all))), 0, 1000)`

The TypeScript implementation algebraically cancels the fractions and uses integer half-up rounding, rather than accumulating floating point error. No bonus points or location-distance consolation was added. Every eligible code has equal weight, regardless of land size. `0<K<N`, distinct eligibility, answer-subset membership and editorial roster limits are validated prior to gameplay. Empty LOCK is rejected; SKIP freezes an empty response at zero. Locked results are immutable until the entire **preview** is explicitly reset.

Examples from Stage 2's fictional N=16 / K=5 validation: exact set 1000; 5 hits + 1 extra 802; 4 hits with 1 miss 873; 4 hits + 1 extra 665; all-selected 0; none 0. For the real pilot rosters `K=8`, one isolated hit may yield **0**: this is approved mathematics, but remains a usability/fairness question.

## Research semantics and source honesty

CLDR week-data keys are defaults for locale software, not universally observed legal or social practice. All three reveal copies qualify that claim. This stage **does not** independently fetch/reparse official CLDR 49 or complete the second research review; it uses the curated Stage 3 pilot data and exact codes. The result includes the original source link and version. The UI states only marked candidates are scored.

The Stage 9 preview map remains Natural Earth **historical low-res**, with unverified upstream version, NOT approved 1:50m v5.1.1. The crosswalk to the approved geometry is still blocked; France's historical fixture name fallback and two point-only markers (Singapore and Bahrain) remain. This stage does not fix the geometry.

## Verification — what really passed

1. `node tools/stage10_engine_check.cjs`: **589,861 checks passed**. It enumerates all 65,536 subsets of a fictional N=16/K=5 round, checks score bounds and monotonicity when adding a true/false place, compares all documented Stage 2 score references, and covers lock immutability, Skip, NEXT, reset, and all three fixture sets.
2. `python3 tools/stage10_browser_checks.py`: **76/76 checks passed**, across 320, 360, 390, 430, 768, 1000 and 1440px. 390px receives full E2E playthrough including pointer/keyboard selection, MOVE guard, Skip, source reveal, a perfect third round, finish and reset. Other viewport sizes run smoke assertions, overflow and no JS errors. These are on the **standalone parity preview**, not the React/Vite bundle.
3. TypeScript files were syntax-transpiled with local global TypeScript; **this is not a typecheck**. Production build, npm lockfile and real React E2E remain unverified because dependencies are not installed.
4. Screenshot samples: `design/stage10/previews/stage10_selection_390.png`, `stage10_claimed_390.png`, `stage10_reveal_390.png`, `stage10_summary_390.png`. Screen-reader and physical mobile-device checks remain unperformed.

## Known defects, risks, and release blockers

**Release blocking / inherited:**
- Fetch and hash **official Natural Earth 1:50m v5.1.1**, validate topology, CLDR↔Natural Earth crosswalk, overseas/disputed conventions, tiny-country hit targets, and geographic meaning.
- Run `npm install`/locked dependency installation, full `npm run typecheck`, `npm run build`, lint/Vitest and actual compiled React Playwright tests; these are NOT replaced by the offline HTML.
- Source integrity SHA256 and independent editorial QA on CLDR 49 curated extraction.
- Add and verify **two more** interesting source-backed questions before a five-round Daily can ship (Stage 11).
- Physical-device/screen-reader/accessibility/focus QA, and security review before release.

**Design issues for owner decision:**
- C1 headline and compact world map are dramatic but small countries still require the roster. Current map geometries and result layers are not a legally reliable border depiction.
- F₀.₇-baseline normalization can make 1–2 correct answers yield zero with K=8. The user-friendly “why zero?” explanation must be assessed with players; altering the approved formula requires a new explicit decision.
- Raw UI still places all 16 territory buttons in a scrollable roster; result view may feel long. Stage 12 polish can improve hierarchy without changing score.
- Results animate through colour changes only; fully authored illustrated map reveal scenes and richer motion are deferred to Stage 12.

## Approval gate — Stage 10

**One short question:** Do you approve the exact scoring feedback and HIT / EXTRA / MISSED reveal, keeping the official geography and npm build as release blockers?

`APPROVE STAGE 10` advances to Stage 11; `REVISE STAGE 10: ...` keeps this stage open. **STOP** until explicit owner response.
