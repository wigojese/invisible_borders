# Design Critique — Evidence Ledger

## Stage 0: pre-implementation constraints (not an interface audit)

1. **High risk: generic atlas fallback.** Prior concepts were rejected for bland typography, backgrounds and texture. Direction C demands authored geometric/typographic compositions and tactile material variation. **Disposition:** hard acceptance criterion for Stage 4 explorations.
2. **High risk: poster competing with the map.** Oversized type and heavy texture must not obscure country boundaries, hit areas or feedback. **Disposition:** two information layers and mobile-size comparison in Stages 4–6.
3. **High risk: unrepresentative cultural maps.** A saturated map can imply certainty where datasets describe partial survey responses. **Disposition:** visible uncertainty and precise source descriptions in Stage 3.
4. **Medium risk: mobile interaction overload.** Freehand geographic selection can be cumbersome. **Disposition:** compare tap-to-claim and adjustable territories in Stage 2; test at real phone widths in Stage 6.
5. **Medium risk: atmosphere is confused with usability.** The original illustrated references are strong in mood but not templates for fine interaction. **Disposition:** separate storytelling surfaces from playable map surface.

No designs have been rendered or visually tested for the app in Stage 0. These are identified risks, not verified defects in an implemented product.

## Stage 2 provisional review

- **High — novelty vs classroom quiz:** country-toggling alone may look like multiple-choice trivia. Stage 4 visual direction must build geographical revelation into artwork, and Stage 6 needs observed comprehension tests.
- **High — explanatory difficulty:** baseline-adjusted F-score mathematically robust against selecting all but not immediately intuitive. Reveal copy must surface hits/extras/misses, with formula behind an optional details disclosure.
- **High — roster editorial selection:** a 12–16-place shortlist must not arbitrarily hide tricky exceptions or bias answer distribution; Stage 3 must design transparent curation rules, document exclusions and validate all official answers.
- **Medium — temporary prototype art:** Stage 2 HTML uses generic system fonts, abstract land, no painting or source-specific art. This is intentionally NOT approved visual identity; art explorations are Stage 4, and do not infer visual consent from Stage 2 approval.
- **Medium — real mobile touch:** headless browser tests verify layout/interaction at widths but not physical finger reach, map gestures or screen reader behaviour. These need later Stage 6/9 tests.

## Stage 6 — UX prototype critical assessment (2026-11-23)

This section critiques the **actual browser-interactive C1 prototype**, rather than earlier conceptual comps. A minimum of five problems were identified and the highest-impact ones corrected **within Stage 6**, not silently postponed.

| Finding | Priority | Evidence | Change now / future obligation |
|---|---|---|---|
| Map disclaimer partly covered the lowest row of pins at 320px | **High** | Initial 320px Chromium screenshot; text/markers collided | **FIXED**: dedicated external disclaimer strip; increased 320px map height; rerendered all 5 sizes |
| Header round counter wrapped at 320px | **High** | Initial 320px gameplay screenshot | **FIXED**: responsive compact topbar typography/padding and nowrap |
| A poster-first screen could make the actual question difficult to find | High | Opening C1 design and repeated bold typography | **MITIGATED**: editorial intensity concentrated on opening/reveal; concise high-contrast question and quiet map layer on playable screen. Still requires participant testing |
| A 16-place map alone penalises tiny islands and keyboard access | High | Stage 2 paper model and dense Stage 6 marker layout | **FIXED IN PROTOTYPE**: synchronised list of labelled controls, keyboard Enter, 44px pins and ≥47px list row. **Not** sufficient proof for real country polygons |
| Select gestures could be confused with map panning | High | Shared map surface | **FIXED IN PROTOTYPE**: visible Select/Move toggles, pointer disabling in Move, functional drag, pinch and zoom/reset; input never mutates claims while panning |
| Users could unintentionally lock an empty map or lose work while clearing | Medium | Round control contract | **FIXED IN PROTOTYPE**: lock disabled at zero, explicit Skip/0, undoable Clear and Undo stack |
| Source semantics can be mistaken for actual human behaviour | High | CLDR calendar default vs social or legal workweek | **MITIGATED**: source-specific question wording, result caveat, links, explicit fiction/real split; further editorial and source-hash work required |
| Dense map labels and patterns can obscure results | Medium | First result view at narrow height | **FIXED**: result schematic note moved outside evidence panel; glyph-coded hit/missed/extra remains readable |
| Error and unsupported content cannot be observed before architecture exists | Medium | No backend or production fetch | **PARTIALLY MITIGATED**: explicit recoverable error, loading, source-gap and locked-state design specimens; simulated only, production behaviour unverified |
| Baseline-adjusted F₀.₇ can return zero for 1–2 perfectly correct claims in an 8-of-16 roster | High | Browser score simulation; differs from lay expectation | **OPEN PRODUCT DESIGN RISK**: scores follow approved formula; plain-language scoring help and breakdown added. Test comprehension before locking formula in Stage 10; no unilateral rule change |
| Decorative typography still lacks the source references' painterly nuance | Medium | C1 Stage 6 poster vs user's picture-book and technical references | **OPEN ART RISK**: no false claim of hand-painted production art; defer professional material/lettering integration to Stage 12 while enforcing Stage 5 clarity |
| Wide-screen app could look like a stretched phone with empty background | Medium | Initial desktop presentation | **FIXED IN PROTOTYPE**: separate editorial field-guide column for wide layouts while retaining mobile interaction model |
| Focus might leak behind a modal | Medium | Score dialog key navigation | **FIXED IN PROTOTYPE**: Escape close and keyboard Tab focus restriction to the dialog's current action |

**Core tension:** visual authorship and mobile legibility are in productive conflict. Direction C should stay bold, but accuracy, hit targets and truthful source captions outweigh ornate decoration on the playable evidence map.

**Before production:** require actual player tests (first-time comprehension, comfortable thumb targets, interruption recovery), real map geometry/area semantics, screen-reader and large-text checks, and two additional independently checked source questions.
