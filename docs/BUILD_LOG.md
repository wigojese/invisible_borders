# Build Log

## 2026-11-23 · Stage 0 — workspace and commission

**Inspected:** existing folder, master prompt, visual bible, user-supplied reference file presence and development runtime.  
**Created:** `docs/PROJECT_STATE.md`, `docs/DECISION_LOG.md`, `docs/DESIGN_CRITIQUE.md`, `docs/CONTENT_SOURCES.md`, `docs/BUILD_LOG.md`, `docs/NEXT_SESSION.md`, `docs/STAGE_PLAN.md`.

**Observed versions:** Node.js 22.16.0; npm 10.9.2; Python 3.13.5; git 2.47.3; pytest 9.0.2; Playwright CLI 1.57.0; Chromium at `/usr/bin/chromium`.

**Not performed (intentionally):** no Git initialization, no framework choice, no npm install, no application scaffolding, no asset generation, no map integration, no gameplay implementation, no browser smoke test.

**Reproduction:** open both Markdown specifications in the project root, read `docs/PROJECT_STATE.md`, inspect `docs/STAGE_PLAN.md`, then wait for explicit Stage 0 approval. Tool versions can be checked with `node --version`, `npm --version`, `git --version`, `python3 --version`, `playwright --version`.

**Testing statement:** file-presence and runtime commands executed successfully. No tests of a nonexistent app have been claimed.

## 2026-11-23 — Stage 1 product definition

- Verified Stage 0 approval from owner (twice).
- Recovered absent continuity documents from `INVISIBLE_BORDERS_STAGE_0_REVIEW.zip` without overwriting existing documents.
- Authored `docs/PRODUCT_BRIEF.md`, comparing exactly three candidate categories and proposing one initial category, three journeys, 2 sample rounds, launch constraints and success targets.
- Updated `PROJECT_STATE.md`, `DECISION_LOG.md`, `NEXT_SESSION.md`, `CONTENT_SOURCES.md`.
- **No application code, executable game, UI prototype, dataset ingestion, or tests created.** Stage 2 remains locked.

## 2026-11-23 — Stage 2 mechanic & scoring review

- Recorded explicit owner approval of Stage 1. Restored latest Stage 1 state/decision/handoff files from the verified Stage 1 archive to reconcile older workspace copies before updating them.
- Created `docs/GAME_RULES.md`, `docs/SCORING_EXAMPLES.md` documenting input comparisons, decision, tutorial, edge cases and score.
- Created the **throwaway single-file HTML** mechanic lab `design/prototypes/stage2_mechanics_comparison.html` using exclusively fictional islands. Not a production app or final art approval.
- Wrote offline design-validation scripts `tools/stage2_scoring_check.py` and `tools/stage2_prototype_smoke.py`; the score checker enumerated 65,536 subsets; tests at 320/430/1000px in headless Chromium via Playwright passed without JavaScript errors or horizontal overflow. Screenshots: `design/previews/stage2_mobile_430.png`, `design/previews/stage2_mobile_result_430.png`, `design/previews/stage2_desktop_1000.png`.
- Browser `file://` and localhost navigation were blocked by administrator policy. Successfully used Playwright `page.set_content` with the HTML source to run genuine headless browser interactions and screenshot checks. This does **not** constitute testing of a served application, deployment, real geodata or user comprehension.
- No npm installation, map import, application scaffold, framework selection or real answer data. Stage 3 remains locked.

**Rerun from project root:** `python3 tools/stage2_scoring_check.py && python3 tools/stage2_prototype_smoke.py`.

## 2026-11-23 — Stage 3 source reliability, pilot content, data contract

- Recorded owner's explicit `APPROVE STAGE 2` and stage-gated boundary. No Stage 4 work initiated.
- Examined exact Stage 3 instructions and binding Stage 1/2 docs.
- Verified current authoritative public sources via browser: Unicode CLDR **49 / 2026-10-22**, pinned `49.0.0` `weekData.json`; Unicode License v3; UTS #35 distinction of `firstDay` vs first workday; Natural Earth 1:50m Countries **5.1.1** and public-domain terms/de facto disputed-boundary treatment; IANA timezone database **2026f / 2026-10-27** candidate.
- **Noted source-documentation drift:** general UTS explanatory snippets can differ from the exact tagged CLDR 49 JSON; all pilot answer values were read from the pinned JSON, not inferred from explanatory examples.
- Wrote `docs/DATA_MODEL.md`, `CONTENT_STANDARDS.md`, updated `CONTENT_SOURCES.md`, plus `data/pilots/README.md`.
- Curated 12 candidates: 3 content-verified A, 6 B research-needed, 3 C rejected.
- Produced three 16-place manually source-verified pilot fixtures using `tools/build_stage3_fixtures.py`; each has 8 positive and 8 negative codes, exact source URLs and uncertainty notes.
- Ran `python3 tools/validate_stage3_content.py`; result: **PASS 192 consistency assertions** (count includes 48 territory truth/classification checks and invariant checks). No official source download/sha, real map geometry join, independent second-editor check, user-device or application testing.
- No actual geographic renderer, graphics explorations, production feature, framework change, backend, package installation or app build.

## 2026-11-23 — Stage 4 visual explorations (owner review)

- Recorded the owner's explicit `APPROVE STAGE 3`. Did not enter Stage 5.
- Read authoritative Stage 4 instructions and visual Bible, Stage 1/2/3 binding decisions and pilot question fixtures.
- Produced **C1 Ink Riot**, **C2 Printed Instrument** and **C3 Night Poster** visual studies, each with opening, gameplay and reveal static HTML compositions: **nine total** at `390×844`. These are **not functional interfaces**.
- Created three different deterministic/procedural print-material grain assets; used installed browser font fallbacks; no font files copied into deliverable.
- Rendered nine actual screenshots in headless Chromium via Playwright `page.set_content` (no file-serving deployment). Each screenshot is native `390×844`; created three contact sheets and three native crop previews. Checked no document-level overflow at 390×844 (fixed-size proof only, **not** responsive layout testing).
- Found and corrected initial visual defects: Stage 4 CSS class mismatch, cropped C1/C2/C3 headlines, wrapping C1 CTA and a clipped C3 reveal explanation. Re-rendered final exports.
- Authored `docs/VISUAL_DIRECTION_REVIEW.md` with tough critiques and conditional recommendation for C1; no chosen subdirection is yet owner-approved.
- **Known limitations:** simplified illustrated world polygons and answer fills are non-factual decoration; score `802/1000` is sample display only and is not computed from the eight-positive CLDR Stage 3 pilot. Real map joins, small-island inspection, font licensing and accessibility/performance testing deferred. Current comps are materially simpler than owner's hand-painted reference artwork.
- **No production app code, source ingestion, working map interactions, final design tokens or new game features.** Stage 5 remains locked.

Regenerate: `python3 tools/build_stage4_visual_explorations.py && python3 tools/render_stage4_comps.py`.

## 2026-11-23 — Stage 5 C1 Ink Riot design system (owner review)

- Recorded explicit owner's `APPROVE STAGE 4 — C1` message. This authorises **only Stage 5**.
- Read authoritative master prompt (Stage 5), visual Bible, Stage 4 critique and established project decisions.
- Created six seeded, reproducible, 640×640 procedural texture specimens; no copyrighted user reference image or font file was included.
- Authored four markedly different typography compositions within C1; four background family examples; seven map state specimens (colour + glyph/pattern); accessible control states and a static mobile game composition using **fictional, deliberately inaccurate abstract regions**.
- Implemented portable static HTML specimens, `tokens.css`/`tokens.json` without choosing React/Vite or a production architecture.
- Rendered genuine headless Chromium screenshots via Playwright `page.set_content` and verified no document horizontal overflow at 320/360/390/430px on the mobile example; no JavaScript errors recorded on preview sheets. Button heights checked >=44px.
- Verified 7 functional text solid-colour combinations >=4.5:1 and 2 graphical feature pairings >=3:1; adjusted functional coral (`#EF624A`) while preserving decorative C1 coral (`#E95539`). Font availability and Debian OFL licence records checked locally for Noto/Inter/EB Garamond. No actual user accessibility testing performed.
- Authored `docs/DESIGN_SYSTEM.md` with status semantics, texture guardrails, mobile layout, font strategy, limitations and explicit approval gate.
- **Not performed:** production application, map polygon integration, verified playtest, 200% text zoom assessment, automated source ingestion, data publish, final hand-painted illustration pipeline, deployment, Stage 6.

**Rebuild:** `python3 tools/build_stage5_system.py && python3 tools/build_stage5_backgrounds.py && python3 tools/render_stage5_system.py && python3 tools/stage5_system_checks.py`.

## 2026-11-23 — Stage 6 UX prototype (owner review)

- Recorded explicit Stage 5 approval from owner: “yes i do approve”. No Stage 7 development started.
- Built standalone, functioning `design/prototype/index.html` from `src/ux.css`, `src/ux.js` and Stage 3 fixed CLDR fixture (three source-backed answers; two *explicitly fictional* flow test rounds).
- Used three Stage 5 original procedural texture assets inlined in HTML; did not ship proprietary font files, user reference photos, a framework selection, deployed site or backend.
- Implemented: opening, fictional tutorial, five rounds, claim/undo/clear, Select and Move modes, drag/pinch/zoom/reset, candidate-list keyboard fallback, lock/skip, F₀.₇ score, non-editable reveal, source disclosure, past results, session atlas/share preview, modal and state demonstrations.
- Initial mobile screenshots revealed 320px topbar wrapping and a schematic disclaimer overlaying bottom-row map pins. **Fixed both**, rerendered. Also added desktop editorial sidepanel and modal focus containment.
- Ran `tools/stage6_ux_smoke.py` via genuine headless Chromium, `page.set_content`: **107 successful assertions** across 320/360/390/430/1000px; screenshots and JSON validation saved. No horizontal document overflow in sampled states, no page errors. This does not constitute physical device, assistive-tech or production networking tests.
- Source semantics for CLDR locale defaults preserved; map positions are intentionally schematic and explicitly not factual geography. Real polygon join, two more verified questions, production architecture, original illustrated assets and release QA remain later stages.

**Rerun:** `python3 tools/build_stage6_prototype.py && python3 tools/stage6_ux_smoke.py`. **Await Stage 6 approval.**

## 2026-11-23 — Stage 7 architecture and renderer decision (owner review)

- Recorded explicit `APPROVE STAGE 6`, which unlocked **Stage 7 only**. No Stage 8 work initiated.
- Inspected master prompt Stage 7, stage plan, Stage 3 data/territory code contract, Stage 2 gameplay/scoring, Stage 5 design system, Stage 6 interactive prototype, existing tool versions and project tree.
- Checked relevant current official docs (Vite 8, React 19, Zod 4, d3-geo, MapLibre, Vitest, Playwright, Natural Earth/TopoJSON) and proposed an SVG/static-asset architecture appropriate for fixed world-view 12–16-region game input.
- Observed current runtime: Node 22.16.0, npm 10.9.2, Python 3.13.5, Chromium `/usr/bin/chromium`; **did not install dependencies, scaffold React, or build production map**.
- Created `docs/TECHNICAL_ARCHITECTURE.md`, `docs/IMPLEMENTATION_BACKLOG.md`, `design/architecture/README.md`, `design/architecture/published-round-v1.schema.json` (architecture-only proposal).
- Built a **synthetic** 16-polygon SVG pointer-event/roster/zoom test, with no true geography or D3/MapLibre dependency: `tools/build_stage7_architecture_spike.py`, `tools/stage7_architecture_checks.py`, `design/architecture/synthetic_svg_probe.html`.
- Genuine headless Chromium: **48 assertions passed** at 320/360/390/430/768/1000px; list/map ID parity, art `pointer-events:none`, move/selection segregation, zoom preserving IDs, no horizontal overflow and no page errors. Outputs: `design/architecture/stage7_browser_check_results.json`, `synthetic_svg_360.png`, `synthetic_svg_1000.png`.
- The test is deliberately **not** a real geographic renderer, performance benchmark or production accessibility test. Stage 3's three content-checked records are still blocked on map integration; Stage 6's two final rounds are still fictional.
- Updated Stage 7 review gate in `docs/PROJECT_STATE.md`, `DECISION_LOG.md`, `NEXT_SESSION.md`, `BUILD_LOG.md` and later `STAGE_PLAN.md`.

**Reproduce:** `python3 tools/build_stage7_architecture_spike.py && python3 tools/stage7_architecture_checks.py`.

**Stop:** Owner approval required before Stage 8.

## Stage 8 · 2026-11-23 · Scaffold and opening shell (approval pending)

- Owner explicitly approved Stage 7 (`APPROVE STAGE 7`).
- Added app scaffold at workspace root, React 19/Vite 8/TypeScript package manifest and configs. No `node_modules` or lockfile: npm registry DNS blocked in this environment.
- Authored C1 poster, decorative fictional SVG, semantic four-view navigation, mock-only Daily/Atlas/About and error handling, plus standalone offline review.
- Wrote local browser smoke harness: 91/91 checks passed at 320/360/390/430/768/1000/1440px, no tested browser page errors.
- Ran global TypeScript transpilation/syntax check on 8 TS/TSX files: 0 diagnostics.
- **Not completed:** `npm install`, `tsc -b` typecheck against production packages, Vite build, production E2E. Cannot pass Stage 8 technical build acceptance without external npm access.
- Created `docs/STAGE8_REVIEW.md` to preserve limitations; Stage 9 remains locked.

## Stage 9, 2026-11-23
- `scripts/prepare_stage9_geometry.py`: source lowres shapefile fixture, Equal Earth paths, SHA256 and crosswalk output.
- `src/geography/GeoLab.tsx` + CSS integrated into Daily. No scores or reveal logic.
- Generated dependency-free Stage 9 review HTML.
- `tools/validate_stage9_geography.py`: 584/584 structural assertions passed.
- `tools/stage9_browser_checks.py`: 126/126 standalone Chromium checks passed at seven widths.
- `tools/check_stage9_source.cjs`: 9/9 TS/TSX transpilation passed; no dependency typecheck.
- npm install and production build not validated. 1:50m source unavailable due offline network.

## Stage 11 — 2026-11-23 (review candidate)
- Added five-round content fixture and source-specific editorial explanations, maintaining 16 eligible / 8 positive classifications in every round.
- Added new polygon rosters for Italy, Spain, Switzerland, Sweden, Poland. Tiny Singapore/Bahrain fallback markers unchanged. Geometry is legacy preview-only.
- Added React local date-scoped checkpoint reconstruction via original pure reducer, local personal atlas, unsaved practice mode, metadata-only atlas archive.
- Added standalone parity preview, tests and visual specimens.
- Passed: local-simulated persistence 20/20, controlled browser preview 47/47, internal content/geo-join checks; TypeScript syntax transpilation (not full typecheck).
- Cannot access npm registry, so no install, no compiled React E2E and no npm production build. Official 1:50m upstream dataset and original CLDR source raw download also unavailable here. Release blockers retained.

## Stage 12 technical attempt — 2026-11-23
- `npm run build` attempted; **failed** because React, React DOM, node type definitions and other npm dependencies are not installed. Errors include `Cannot find module 'react'` and missing JSX typings. This does not demonstrate a source-level TypeScript bug or a production pass. The React/Vite build remains a release blocker.
- Standalone Chromium smoke: 72/72 Stage 12 checks; additional 9/9 focus/atlas/forced-colour checks.
- Contrast regression: 12/12 tested small text/control pairs >=4.5:1, minimum 6.52:1.
- Baked source illustrations total ~184KB WebP, authored source SVG retained. No third-party illustration files or font files included.

## Stage 13 — 2026-11-23

- Ran all previous Stage 12 browser/reduced-motion/contrast checks successfully. Ran Stage 10 scoring model, Stage 11 persistence model and content fixtures, and Stage 9 low-res geography validation.
- Ran Stage 13 browser audit: 99/99 standalone-browser checks. Ran 80/80 manual official CLDR 49 reference-value comparisons. Ran 65,536 scoring-selection combinations; observed 75.25% zeros for uniform random subsets (design risk, not incorrect calculation).
- Corrected Stage 11/12 editorial Round 5 source copy: weekend start is different from calendar first day. Extended provenance metadata for rounds 4 and 5.
- `npm run build`: **FAILED**, no installed React/JSX/npm dependencies. Upstream curl request failed DNS resolution. No production compilation or real-origin E2E claimed.
- Wrote `docs/QA_REPORT.md`, `docs/CONTENT_AUDIT.md`; Stage 13 release verdict **NO-GO**.

## 2026-11-23 — Stage 14 owner handoff preparation

- Owner approved Stage 13 as a release **NO-GO** and explicitly restricted Stage 14 to handoff-only preparation.
- Inspected `package.json`, `src/`, Stage 13 browser QA, content audit, geometry preview metadata, and the earlier npm build error log.
- Added installation/runbook, release note and blocker ledger documents; no hosting, deployment or npm installation attempted in this handoff stage.
- Important: no lockfile, official 1:50m dataset, independent editorial sign-off, or compiled React production artifact is available; no successful production build is claimed.
- Handoff hash/integrity verification and package snapshot evidence are recorded separately in `design/stage14/` after packaging.
