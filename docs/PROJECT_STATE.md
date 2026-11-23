# Invisible Borders — Current Project State

**As of:** 2026-11-23  
**Stages explicitly approved:** 0–10. Stage 8 visual shell and Stage 9 interaction baseline were approved *with outstanding release blockers*.  
**Stage delivered for review:** **11 — Five-round pre-release Daily, local progress, personal atlas. NOT APPROVED.**  
**Next stage:** 12 (original illustration and motion) **LOCKED until explicit owner approval**.

**Art direction:** Direction C / C1 Ink Riot, with clarity of C2 map controls.

## Stage 11 new deliverables

- Five-round fixed pilot using CLDR 49 source-inspected values: `public/data/geo/stage11_five_rounds.json` + copy + curated manifest.
- Two additional manually source-inspected CLDR rounds, **independent source ingestion and sign-off outstanding**.
- Validated local daily checkpoint and five-plate collected atlas: `src/game/daily.ts`, modified React screens, separate unsaved practice.
- Standalone HTML playable review: `INVISIBLE_BORDERS_STAGE_11_OFFLINE_PLAYABLE.html`.
- Verification: **47/47** headless browser preview checks in a controlled storage polyfill; **20/20** model persistence tests in simulated localStorage; internal content checks passed. **None is a compiled production build test**.

## Non-negotiable outstanding blockers

1. Official Natural Earth 1:50m v5.1.1 verified dataset and geometry integration.
2. CLDR-to-geometry crosswalk, small-island/overseas/dispute audit.
3. npm dependency installation, typecheck, React/Vite **production build** and compiled E2E.
4. Independent original Unicode CLDR 49 source ingestion/raw SHA256, second editorial reviewer, final release sign-off for two new rounds and earlier three.
5. Physical mobile/screen-reader/performance tests, broader non-calendar content and real rotating Daily publication.

**Stage 11 decision gate:** Approve local five-round and atlas UX *as a prototype baseline*, not production readiness; or request specific revision. Do not start Stage 12 without explicit response.
