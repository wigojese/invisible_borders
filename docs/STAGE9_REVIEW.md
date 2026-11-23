# INVISIBLE BORDERS — Stage 9 Geography & Territory Selection Review

**Date:** 2026-11-23  
**Status:** Delivered for owner review, **NOT APPROVED**. Production geography remains **BLOCKED**.  
**Explicit approval received:** Stage 8 visual shell baseline, with production npm-build verification still outstanding.  
**Scope:** Stage 9 only. No scoring, lock/reveal, daily-five completion, saving, accounts or deployment.

## Decision summary

A real-map territory selection interaction now exists **in the React application source** (`src/geography/GeoLab.tsx`) and **as a separate, self-contained offline HTML review artifact** (`INVISIBLE_BORDERS_STAGE_9_OFFLINE_MAP_PREVIEW.html`). It uses the approved C1 Ink Riot controls, the SELECT/MOVE separation, zoom, Undo/Clear, a territory list, and three Stage 3 pilot question prompts. It **does not** use the approved Natural Earth 1:50m map: that version could not be downloaded into the offline workspace. The test map uses a coarser historical Natural Earth fixture and must not be promoted directly to production.

### Live architectural source (not yet compiled)

- `src/geography/GeoLab.tsx` — React selector, one canonical selection array, SELECT/MOVE, pointer pan, viewBox zoom, territory roster, status notifications, loading/error path, no score or answer reveal.
- `src/geography/geoLab.css` — textured C1 interface with crisp polygon evidence boundaries. Separate decorative non-hit layer, responsive columns.
- `src/app/App.tsx` — `Daily` now renders the geography lab instead of an imaginary-map preview. The Home, Atlas and About remain Stage 8 shell views.
- `public/data/geo/stage9_lowres_preview.json` — flattened Equal Earth SVG paths from real, simplified, historical Natural Earth lowres geometry, plus audited pilot-code roster and source gate metadata.
- `scripts/prepare_stage9_geometry.py` — reproducible generation from locally installed pyogrio example shapefile. **Requires that exact fixture path.** Do not substitute another source silently.

### Owner-accessible preview

- `INVISIBLE_BORDERS_STAGE_9_OFFLINE_MAP_PREVIEW.html` is a **dependency-free test harness**, not an output of React/Vite. Its JavaScript recreates Stage 9 interaction rules and embeds the same generated geographic data. Works without fetching any remote libraries. Does not test the actual React bundle.
- Three pilot questions only (source-backed content from Stage 3); **the correct answers are deliberately not revealed at Stage 9**.
- The world can be selected by actual map outline where sufficiently resolved, or by the list for all sixteen candidates.
- Markers for Singapore and Bahrain are explicitly approximate point locations (not fabricated national polygons). Their **full-size roster buttons** are the accessible fallback; the dots themselves should not be relied on for touch input.

## Geographic source and factual boundary

**Approved target not available:** Natural Earth 1:50m Admin-0 Countries v5.1.1, published on the official downloads page: https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-0-countries-2/ . The official publisher explicitly states that it depicts de facto boundaries and that map units may be needed to depict separate overseas regions. The canonical 1:50m download, integrity hash, licence notice and exact crosswalk are still missing and cannot be claimed verified.

**Actual local preview source:** historical `naturalearth_lowres.shp` distributed as a `pyogrio` package test fixture. Its *local* SHA-256 is recorded in the generated JSON and its exact upstream release **has not been verified**. It contains 177 geometries; due to its coarse resolution two of the 27 unique candidate regions (Singapore and Bahrain) have no polygon. France is identified with a human-audited name fallback because this particular historical fixture uses invalid `iso_a3 = -99` for France. That special case MUST be re-audited against the approved source before release. All 25 other candidates have polygons, but that is NOT a claim about jurisdictional accuracy or administrative detail.

**Projection:** Equal Earth (EPSG:8857), built from WGS84 coordinates with fixed 900×452 viewBox. The polygon paths—not illustrated paper edges—are the pointer hit targets; all map geometry is fixed to a single projection. Screen area and geographical area are different concepts; the Stage 2 scoring is based on selected country identifiers, **not map pixels**.

**No political endorsement:** Natural Earth's map is one representation of de facto boundaries. Disputed territories and overseas classifications need explicit editorial decisions, alternative geography or exclusions. A CLDR region code must not be silently interpreted as asserting political sovereignty.

## Crosswalk and tests

- Three approved Stage 3 fixtures contain 16 candidates and eight answers each. Union of candidates = **27 unique two-letter CLDR codes**.
- The lowres map has **25 polygon-backed candidates plus two explicit point-only fallbacks**. No missing/unmapped candidates.
- The question roster and answer identifiers are copied **unchanged** from Stage 3 fixtures. The game does not use the answer identifiers at Stage 9, so no spoiler/score logic is mixed into the selector.
- Data structural audit: **584/584 checks pass** for code consistency, source warnings, per-feature SVG path syntax, representative points and exact Stage 3 fixture correspondence. This is not geographic legal or version-authenticity QA.
- Offline Chromium UX run: **126/126 checks pass** across 320, 360, 390, 430, 768, 1000 and 1440px. Tested list selection, map selection, keyboard selection via list, Undo, SELECT/MOVE gating, zoom/reset, changing the pilot and clearing old claims, and lack of horizontal page overflow. The checks ran against the **standalone review harness**, not React.
- React/TSX syntax transpilation: **9/9 source files**, no reported syntax errors. **Production TypeScript typecheck, `npm install`, `vite build`, and React end-to-end tests remain unverified** because dependency installation is unavailable in the current workspace. This is an explicit outstanding **release blocker** inherited from Stage 8.
- Desktop and mobile screenshots are in `design/stage9/previews/`.

## Critical UX findings

1. **Small countries are not reliably finger-selectable at world zoom.** The full-sized accessible list is the essential fallback, not an optional extra. Zoom can help larger countries; small-country insets or higher-resolution source geometry will be required for deeper spatial interaction.
2. **High-density regions are difficult at the phone's global overview.** The two-column roster below the map gives a workable alternative, at the cost of making the screen relatively long. Later usability review should consider tabs, a filtered roster or floating map-to-list control, without changing the source-of-truth IDs.
3. **C1 typography stays outside geographical evidence.** Decorative overlays have no pointer events. All eligible regions share yellow; selected regions use coral; the list uses a check mark in addition to fill colour.
4. **The Stage 9 label must stay visible.** The user must not mistake a preview using a legacy lowres fixture for a fully audited world map.

## Release blockers and future stage boundaries

**Must fix before product release:** fetch/hash the approved Natural Earth v5.1.1 50m dataset; inspect correct ISO/CLDR joins and dependent territory splits; treat missing islands with real source-based insets or an audited name/location fallback; verify source versions independently; check projected polygon topology and boundary expectations; add map readout/accessibility audit; run actual npm typecheck/build and React E2E in an environment where dependencies are available; conduct physical-device testing. These gates are NOT waived by owner acceptance of this **preview**.

Stage 10 can implement deterministic scoring and result feedback **only after the owner approves the Stage 9 interaction model**, but it must remain clearly non-production while the geometry/build blockers above are unresolved. Stage 11 must still supply two additional independently checked questions before a real Daily Five can ship.

## Owner decision — one specific question

**Approve Stage 9 SELECT/MOVE, zoom and accessible-list behaviour as the baseline interaction, while requiring the official 1:50m geometry join and npm production build before release?**

Do not start Stage 10 until owner answers explicitly.
