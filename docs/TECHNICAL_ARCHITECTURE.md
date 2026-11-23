# INVISIBLE BORDERS — Stage 7 Technical Architecture
## C1 Ink Riot · SVG Geographic Instrument · Architecture proposal for owner approval

**Status:** Stage 7 completed for review, **NOT APPROVED**. 2026-11-23.  
**Owner approvals:** 0–6 inclusive. Stage 4 chose C1 Ink Riot; Stage 5 confirmed tokens/materials; Stage 6 confirmed the five-round mobile UX and SELECT/MOVE controls.  
**This document is a design/architecture deliverable, not a production implementation.** The Stage 6 standalone HTML prototype remains the only playable artifact; it uses schematic map locations and three source-checked + two fictional rounds.

## Decision in one sentence

**Recommend a static Vite + React + strict TypeScript client, with preprojected SVG paths generated at build time from audited Natural Earth geometry and an independent accessible territory list.** Keep the game rules as pure TypeScript functions, validate all question packs at build time, and use no hosted map service, account, server, or runtime AI.

### Why this choice fits the already approved game

- A single, fixed world map; **12–16 selectable geographic units** per round; maps are illustrations and factual instruments, not turn-by-turn navigation.
- The product's visual identity depends on unusual compositing, printed edges, textured backgrounds, organic type and an expressive reveal. These are naturally combined with ordinary HTML/CSS and SVG rather than locked to a tile-map style.
- SVG shapes can be addressed with a durable geographic ID, styled with state classes, and rendered alongside sharp patterns/labels. A text roster provides equivalent input when countries are tiny or inaccessible.
- No requirement for global high-zoom street maps, geocoding, geospatial tile streaming, 3D pitch, huge point clusters or satellite imagery.

This is a **proposed technical architecture**. The positive SVG behavior check described below is synthetic: it does not verify rendering actual international borders, a D3 projection, or MapLibre performance.

## 1. Source-of-truth constraints (from previous approved stages)

| Concern | Binding requirement | Architectural consequence |
|---|---|---|
| Product | English-first; 13+; mobile-first browser game; 5 rounds | static-first web app with a compact guided flow |
| Content | first category Everyday Conventions; CLDR 49 pinned for three pilot questions | immutable versioned content pack; source/version shown to player |
| Geography | 12–16 eligible per round; only eligible codes are scored | no automatic binary answers for the whole world |
| Scoring | baseline-adjusted F₀.₇, up to 1000/round; skip/empty = 0; all = 0 | pure scoring module with exhaustive tests |
| Input | independent SELECT/MOVE modes; tap-to-claim, undo/clear, zoom and roster fallback | single shared selection state; map and list never diverge |
| Visuals | C1 Ink Riot, paper/gouache/halftone; functional geometry stays crisp | three isolated rendering layers; map never warped by decorative texture |
| Integrity | three existing CLDR answer records are content-verified, **not map-verified** | no release until geometry joins, source ingest checks and second editorial review |
| Scope | no login, monetisation, tracking, live servers or multiplayer | no backend dependencies in MVP |

## 2. Renderer decision — explicit trade-off

| Criterion | SVG + D3 geo path generation | MapLibre GL JS |
|---|---|---|
| World-map selection of 12–16 eligible shapes | **Very suitable**; direct path targeting; simple state markers | Suitable; queryRenderedFeatures and style layers add setup |
| SELECT versus MOVE mode | Straightforward pointer gating and transforms | Native gestures helpful but must be gated against selection |
| Tiny countries and islands | Still difficult; needs insets/roster; not solved by SVG alone | Still difficult; zoom/insets/roster required |
| Projection and fitting | Build-time `d3-geo` + stable viewBox, audited projections | Flexible camera/tiles/projections at runtime |
| Decorative C1 print compositing | **Direct CSS/SVG coordination** | Can overlay HTML/SVG, but canvas style/projection sync adds complexity |
| Keyboard alternative | Directly controlled companion territory list | Companion territory list still essential |
| Runtime load and offline usage | **One local SVG asset bundle; no tile server** | WebGL engine plus style, tile or bundled GeoJSON setup |
| Multiple world zoom levels/street detail | Weak beyond modest zoom; may require revised strategy | Strong and extensible |
| Geometry hit testing | Native SVG pointer target; hit regions require accessibility audit | Feature-query hit testing; must account for layers, tiles and occlusion |
| Risks | SVG DOM/fragment count, small features, clipping during zoom | Larger dependency/render complexity, GPU fallback and art-layer sync |

**Recommend SVG** for MVP; **consider MapLibre later** only if requirements expand to continuous worldwide exploration, deep zoom, high-volume features or raster basemaps. Do not add MapLibre “just in case.”

Reference documentation: https://d3js.org/d3-geo/path ; https://maplibre.org/maplibre-gl-js/docs/ ; https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/pointer-events ; https://github.com/topojson/topojson-client .

### Renderer boundaries

The MVP should ship an `<svg viewBox="0 0 W H" preserveAspectRatio="xMidYMid meet">` map.

- **Background artwork (noninteractive):** paper/grain/gouache behind the instrument, either CSS or optimised image. Contains no factual shapes or selection targets.
- **Truth geometry (interactive layer):** projected real country/territory paths from verified licensed source. Each eligible `<path>` carries a `data-region-code` and a distinct stable key. Path fill/stroke and hit testing use the same geometry; decorative jagged clipping is **not** allowed to modify the truth shape. Ineligible world stays clearly unscored.
- **Overlay artwork (noninteractive):** printed hatching, stamps, registration marks, handwritten notes; CSS `pointer-events:none`, `aria-hidden=true`, and no distortion of the map hit layer.
- **UI overlays (interactive outside the map):** selection ledger, instructions, mode buttons, zoom buttons, legend and territory-list fallback; no overlap over eligible shape targets on small screens.
- **Selection is by canonical code, not pixel coordinates.** Multipolygon pieces mapping to one legitimate source code all share that code. Clicking any piece toggles the entire scored unit. Lists/insets handle thin and tiny areas.

The Stage 7 synthetic-browser test confirms SVG/list sharing and art pointer-events behaviour only; **not** geographic correctness. The map geometry source from Stage 3 is **Natural Earth 1:50m Admin-0 countries v5.1.1 (proposed)** with an explicit code crosswalk and de facto-boundary warning. The exact join must be signed off in Stage 9. Natural Earth countries may not represent the same overseas entities as the CLDR region table; exclude or audit mismatches instead of guessing names.

## 3. Component architecture

```mermaid
flowchart TD
  Boot[App Boot / Versioned Content Loader] --> App[React App Shell]
  App --> Flow[GameFlow reducer / selectors]
  App --> Poster[Poster typography + static illustration]
  Flow --> Game[Round Screen]
  Game --> Geo[SvgWorld / eligible paths]
  Game --> List[Accessible Territory Roster]
  Geo --> Action[claim region-code]
  List --> Action
  Action --> Flow
  Flow --> Score[Pure score module]
  Score --> Reveal[Result explanation + markers]
  App --> Store[Browser storage adapter]
  App --> Atlas[Personal Atlas / local summaries]
  Geo --- Art[Decorative overlay: no pointer events]
```

**Ownership boundaries:** `GameFlow` owns the canonical eligible selected-code set, round/phase transitions and record of locked answers; `SvgWorld` owns only current pan/zoom viewport state and path presentation. `scoreRound` consumes explicit `selected`, `eligible`, `answers` sets and never reads the DOM, storage or clock. `Roster` and `SvgWorld` dispatch the *same* typed `CLAIM` action, guaranteeing parity.

UI primitives are lightweight semantic HTML + CSS using approved Stage 5 tokens. Avoid canvas-like custom button hit zones, heavyweight motion libraries or excessive global state libraries.

### Suggested production source tree (TO CREATE IN STAGE 8, not created now)

```text
/invisible_borders/
  package.json, package-lock.json, index.html, vite.config.ts, tsconfig*.json
  public/
    art/              # approved compressed background assets only
    fonts/            # redistributable licensed assets if approved
    data/             # generated version-pinned and hashed static bundles
  src/
    app/
      App.tsx
      bootstrap.ts
      gameReducer.ts
      routes.ts       # tiny hash/router abstraction; no router dependency yet
    domain/
      types.ts
      scoring.ts
      dailySeed.ts
      gameMachine.ts
      selectors.ts
    content/
      questionSchema.ts
      validatePack.ts
      loadPack.ts
      provenance.ts
    geography/
      SvgWorld.tsx
      TerritoryPath.tsx
      mapViewport.ts
      regionCrosswalk.ts
      geoAssets.ts
    components/
      TerritoryRoster.tsx
      ModeControls.tsx
      RoundHeader.tsx
      ScoreBreakdown.tsx
      SourceNote.tsx
    screens/
      IntroScreen.tsx
      TutorialScreen.tsx
      RoundScreen.tsx
      RevealScreen.tsx
      AtlasScreen.tsx
    styles/
      tokens.css
      typography.css
      instrument.css
      print-layers.css
    persistence/
      storage.ts
      migrations.ts
    accessibility/
      announcements.ts
      reducedMotion.ts
  scripts/
    prepareGeography.ts  # explicit offline generation (only after Stage 9 source checks)
    validateContent.ts
  tests/
    domain/, content/, geography/, a11y/, e2e/
```

The existing `design/prototype/` remains a **reference**, not application code to paste wholesale. In particular, the Stage 6 string-interpolated HTML and its session-only state should be replaced with typed React components and a reducer rather than promoted directly to production.

## 4. Data contract, provenance, publication and data lineage

### Content model (proposal; do not overwrite Stage 3 originals)

```ts
// Proposed architecture contract (not yet committed app code)
type RegionCode = string;      // validated canonical 2-letter CLDR region key
// Eligible codes are explicit; no world-wide implicit true/false.
type Uncertainty = 'source-recorded' | 'qualified' | 'blocked';

type SourceCitation = {
  publisher: string; title: string; url: string;
  version: string; releaseDate: string; accessedDate: string;
  licence: string; derivation: string; limitations: string;
};

type PublishedRound = {
  schemaVersion: 1;
  id: string;
  category: 'everyday-conventions';
  language: 'en';
  promptText: string; // plain text, no embedded HTML
  emphasis?: { start: number; end: number }; // optional verified character range
  instruction: string;
  eligibleCodes: RegionCode[]; // 12–16, unique, 3–9 positives
  answerCodes: RegionCode[];   // nonempty proper subset of eligible
  labels: Record<RegionCode,string>;
  source: SourceCitation;
  answerMethod: string;
  evidenceStatus: 'publishable';
  explanation: { headline: string; body: string; caveat: string };
  geometryBundleId: string;
};

type DailyPack = {
  schemaVersion: 1;
  dayKey: string; // explicit YYYY-MM-DD injected; boundary policy chosen in Stage 11
  contentRevision: string;
  geometryRevision: string;
  rounds: [PublishedRound,PublishedRound,PublishedRound,PublishedRound,PublishedRound];
};
```

**Validation:** Use Zod 4 for structural parsing (safeParse) at build time, augmented by typed cross-field invariants (not expressible by schema alone): unique IDs, exactly five published rounds, 12–16 eligible codes each, 3–9 true answers and at least three false, answer subset of eligible, 100% `code -> geometry feature` joins, known classifications, source URL/version/limitations, reviewed licences, no fictional content, no unresolved editorial flags, and well-defined evidence status. Developer fixtures have a **different** discriminator and must be rejected by the publish command. Output one validated frozen JSON artifact per pack with SHA256 manifest, not live API answers.

**Trust boundary:** Round `promptText` and explanation are text rendered as text, never inserted via `dangerouslySetInnerHTML`. The Stage 6 use of inline `<em>` in a string is a prototype convenience that must be replaced. URLs parsed to permit `https:` only. Any source HTML or CSV downloaded for preprocessing is untrusted input.

### Source-to-screen pipeline

```mermaid
flowchart LR
  A[CLDR 49 pinned source] --> B[Extract authoritative keyed values]
  C[Natural Earth v5.1.1 geometry] --> D[Normalize + simplify offline]
  D --> E[Code/geometry crosswalk audit]
  B --> F[Eligibility & answer classifications]
  E --> G{Publish gate}
  F --> G
  G -->|All checks pass| H[Versioned content JSON + map SVG paths]
  G -->|Any ambiguity| X[Block / quarantine]
  H --> I[Client loads local assets]
  I --> J[SVG paths + region ID list]
  I --> K[Game reducer + pure score]
  J --> L[Reveal with provenance]
  K --> L
```

**Preprocessing:** Pin Natural Earth zip release and SHA checksum after fetching and archiving; parse the official geometry archive, audit boundaries and metadata, make a `sourceCode -> mapFeatureIds[]` crosswalk by reviewed code fields (never name fuzzy matching), project with D3 geo equirectangular / another approved static projection, simplify deterministically at map-scale, preserve meaningful small pieces through an exception list, and export small per-country path strings plus a context-land path. An optional TopoJSON archive can reduce duplication and preserve shared arcs in the *build pipeline*; runtime does not need raw shapefiles.

**Projection / map fairness:** A projected map changes apparent land area. Stage 2 scoring is **per eligible code**, not per screen area or landmass size, so projection cannot affect score. It *can* distort perceived region size and tap access, so the Stage 9 tests must inspect at least two world projections and manually audit edge cases.

**Extra caveat:** Natural Earth's de facto political boundary policy is not a statement about the rightful sovereignty of any territory. In disputed cases, either apply a sourced, explicit neutral convention appropriate to the question or exclude the territory. Do not quietly imply territorial recognition.

## 5. State machine, deterministic behavior and persistence

```mermaid
stateDiagram-v2
  [*] --> intro
  intro --> tutorial: start tutorial
  intro --> round: skip tutorial / start Daily
  tutorial --> round: complete or skip
  round --> round: claim / unclaim / undo / mode change / move map
  round --> reveal: lock / skip (once)
  reveal --> round: next (if rounds left)
  reveal --> atlas: next (after round 5)
  atlas --> reveal: inspect prior locked result
  reveal --> atlas: back to atlas (read only)
```

Implement as **typed reducer with guards**: a `LOCK` event is ignored unless phase is `round` and index equals number of committed results; a `CLAIM` only applies to an eligible code and only in `round`+`SELECT`; `MOVE` affects viewport, never truth. All transitions are deterministic: events + current state -> next state. UI animations observe committed states; they do not control the scorer. A reducer double-submit must not generate a second result.

**Daily seed:** Define pure `pickDailyQuestions(pack, dayKey, contentRevision, seedSalt)` with stable hash and seeded PRNG (e.g. Mulberry32 or xorshift with explicit unsigned 32-bit arithmetic), then shuffle only an already-verified, immutable eligible question pool. However, **do not choose day-boundary timezone or launch schedule in Stage 7**: Stage 11 must decide whether the Daily is local-date, UTC-date or published global pack and verify fairness/repeatability across devices. For the MVP a prebuilt, signed-off 5-question day pack is safer than asking the client to randomly find five valid items.

**Local persistence:** Versioned localStorage draft (`ib:daily:v1:<dayKey>`), safely parsed and migrated. Store dayKey, contentRevision, current round index, only *selected codes* and locked outcomes (never raw source snippets/PII); keep only if the pack revision matches. Handle quota errors, malformed JSON, private browsing, refreshed tabs and changing question revisions gracefully. No registration, identity, analytics, leaderboard or remote storage. A player can edit localStorage; rankings and strict anti-cheat are out of scope.

**Routing and deep links:** Initially one root route, optional `/#/atlas` for already completed local records. Share text contains a score and a root URL with no answer payload. Never put hidden truth, raw answers, user selections or personal IDs in share links. Archive/challenge routes are deferred until separate approval.

## 6. Dependencies — minimal and verifiable

- **Vite 8**: static SPA build and development tooling, no server needed at runtime. Official Vite docs require Node >=20.19 or >=22.12; observed Node `v22.16.0` qualifies. https://vite.dev/guide/ and https://vite.dev/releases
- **React 19 + react-dom**: small declarative view model for five screens and map/roster parity; no framework-level server rendering. https://react.dev/versions
- **TypeScript strict mode**: types for canonical region IDs, actions, content and map contracts. Determine actual supported version from package registry and lockfile in Stage 8, not by speculative exact version in this document.
- **Zod 4**: validate source-pack and storage inputs at runtime and build time. https://zod.dev/
- **D3 geo** (build/preprocess): author projection and path strings; an SVG viewBox displays outputs. The D3 runtime geographic subsystem is optional if all paths are built offline. https://d3js.org/d3-geo/path
- **TopoJSON client** (build/preprocess only if selected input is TopoJSON): convert topology to GeoJSON features. https://github.com/topojson/topojson-client
- **Vitest**: pure reducer/score/source unit tests. https://vitest.dev/guide/
- **Playwright**: real-browser multi-viewport/touch-emulation checks; planned Chromium/Firefox/WebKit, noting only Chromium is currently verified locally. https://playwright.dev/docs/emulation
- **CSS/SVG, no component suite**: preserve Direction C's hand-crafted typographic compositional grammar and reduce design-system conflicts.

**Not choosing** Redux, Zustand, TanStack Query, Next.js, MapLibre, a state-machine package, UI kit, remote tile provider or animation framework for the MVP. Any later addition must be justified by a demonstrated requirement.

## 7. Performance, touch and accessibility acceptance strategy

### Performance budgets (provisional targets; to measure in Stages 8–13)

- Route 1 app JS + CSS initial transfer target **under 200 kB compressed** excluding images; do not promise this until a real Vite build report.
- First playable map JSON/SVG bundle target **under 250 kB compressed**; if geography cannot meet it without unacceptable coastline loss, measure and revisit the budget.
- First painted mobile view with legible text ideally <2.5 seconds on a simulated slow connection; real budget, network conditions and hardware to be set after first build.
- Do not ship a full high-resolution basemap, raster tile server, multiple redundant font weights or unbounded animated noise layers.
- Load one map geometry manifest, not a fresh external map fetch for every round. Keep printed texture dimensions bounded and compress images to AVIF/WebP where quality is maintained. Do not downsample functional labels.

### Accessibility contract

- The country roster is a **true full input alternative** for keyboard, voice-control and screen-reader users; eligible codes and selected states announced in text. The map itself can remain secondary/aria-hidden if semantics would be duplicative; validate this with assistive tech.
- Controls >=44×44 CSS pixels; small-country real polygon target is not considered sufficient—provide list and when relevant an inset/expanded hotspot. Ineligible map area is not clickable.
- SELECT/MOVE is explicit and announced. Panning must not accidentally toggle a country; wheel/pinch zoom must not trap page scrolling outside a clearly bounded map interaction.
- Both colour + symbol/hatch indicate HIT, MISSED, EXTRA and SELECTED states. Content explanations are readable without motion or colours.
- Motion and audio optional. `prefers-reduced-motion: reduce` disables poster fractures and travel transitions while preserving state announcements.
- Respect text zoom to 200%, landscape layouts, 320/360/390/430/tablet/desktop width, right/left focus order and contrast. Review actual device and screen-reader behavior later; do not claim WCAG compliance from colour swatches alone.

### Test plan and stage mapping

| Stage | Verification gate | Evidence required |
|---|---|---|
| 8 | `npm run build`, TypeScript strict, lint, Vitest boot, shell browser checks | real running preview and screenshots |
| 9 | 16/16 code-to-geometry joins, click/pointer/zoom consistency, microstate and overseas islands, visual map QA | real polygon selection screenshots, crosswalk report |
| 10 | exhaustive F₀.₇ invariants; lock guard; complete round smoke; reduced-motion reveal | score fixtures and browser E2E |
| 11 | 5 real published rounds, pinned source and date semantics, storage reload/corruption, daily determinism | pack-manifest and end-to-end daily |
| 12 | original textures/art ownership, image optimisation and interaction polish | visual diffs and transfer audit |
| 13 | desktop + mobile responsive, keyboard, VoiceOver/TalkBack where available, browsers, security/factual review | release-blocking QA ledger |
| 14 | approved deployment target/credentials, static hosting/404 fallback, final handoff | deployed origin smoke + rollback instructions |

## 8. Risks and non-goals

| Risk | Severity | Mitigation / owner of later proof |
|---|---|---|
| CLDR regions != Natural Earth country/map unit polygons | **High** | explicit audited crosswalk; block unverifiable codes; Stage 9 |
| Three verified questions cannot power a real five-round Daily | **High** | two more source-checked, mapped, edited questions; Stage 11 |
| Tiny or multi-piece regions are hard to touch | **High** | eligible-region roster, insets/expanded targets; Stage 9 |
| C1 textures obscure map evidence | **High** | artwork on non-interactive layer and printed mask limits; Stages 9/12 |
| User expects a world-wide survey, but only 16 codes scored | **High** | clear roster legend and explicit unscored world; Stages 9/10 |
| Client answer keys easy to inspect | **Known trade-off** | acknowledge casual social game, not secure competition; backend out of scope |
| Daily seed and storage shift across time zones | **Unresolved** | explicit policy decision, test at midnight/DST; Stage 11 |
| Native SVG can lag with unsimplified data | **Unresolved** | measured polygon path budget and mobile Chrome checks; Stage 9; consider GL fallback only with evidence |
| Source licences/fonts and use rights are unclear | **High** | signed-off asset/source inventory before inclusion; Stages 9/12 |
| Stage 6 source used string HTML insertion | **Medium** | replace with plain-text React rendering; Stage 8/10 |

### Deliberate MVP non-goals

Multiplayer, server anti-cheat, account registration, payments, real-time crowdsourced cultural survey, AI content generation, authoring UI, arbitrary map-region drawing, full-on geospatial tile maps, offline-first service worker, native phone apps, political claims about borders, and publishing without a second editorial review.

## 9. Stage 7 synthetic proof: what passed and what it DOES NOT prove

Generated `design/architecture/synthetic_svg_probe.html` with sixteen artificial polygons and a keyboard-friendly roster. In real headless Chromium at 320, 360, 390, 430, 768 and 1000 CSS pixels, 48 assertions passed: roster and SVG share stable IDs; the decorative layer with `pointer-events:none` does not intercept path clicks; MOVE mode does not claim; zoom preserves selected IDs; no sampled horizontal overflow or page errors. Outputs: `synthetic_svg_360.png`, `synthetic_svg_1000.png`, `stage7_browser_check_results.json`. Generated by `tools/build_stage7_architecture_spike.py`, checked by `tools/stage7_architecture_checks.py`.

**Not tested:** D3 itself, Natural Earth geometry, MapLibre, hundreds of complex real paths, accessibility on devices, Lighthouse timings, network transfer, WebKit/Firefox, precision of real country crosswalks, or direct performance comparison between competing engines. This is a *capability spike*, not proof that SVG will always be faster.

## 10. Architecture decision and gate

**Decision proposed:** **Vite 8 + React 19 + strict TypeScript + Zod 4 + build-time D3-geo SVG**; source-checked Natural Earth geometry in later stage, functional roster, pure F₀.₇ scorer, static pack, privacy-preserving local progress. **No production scaffold or real map integration has been started.**

**Question:** Approve **SVG/preprojected geometry with the proposed React + TypeScript static architecture** for the MVP, or request a specific revision?

`APPROVE STAGE 7` / `REVISE STAGE 7: [change]`

**STOP — Stage 8 remains locked.**
