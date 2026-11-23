# INVISIBLE BORDERS — STAGE 6 MOBILE UX SPECIFICATION

**Date:** 2026-11-23  
**Status:** COMPLETE FOR OWNER REVIEW; NOT YET APPROVED  
**Approval required for next stage:** Stage 6: 360px round flow and map/select controls  
**Binding decisions:** Stages 0–5, especially C1 Ink Riot, Claim & Lock, 12–16 selectable places, 5 rounds, no timer, baseline-adjusted F₀.₇, source-labeled CLDR 49 conventions.

## 1. Actual prototype

- **Open**: `design/prototype/index.html` (one standalone HTML file, embedded CSS/JS and three original procedural textures; **no server, npm, runtime installation or live network request**).
- **Build source**: `design/prototype/src/ux.css`, `ux.js`, `tools/build_stage6_prototype.py`.
- **Screen evidence**: `design/prototype/previews/00_intro_{320,360,390,430,1000}.png`, `02_gameplay_{...}.png`, `03_reveal_{...}.png`, plus tutorial, a genuine-scored result, final atlas, and designed state sheet at 390px.
- **Machine-readable check log**: `design/prototype/previews/stage6_ux_checks.json`.
- **Rebuild / retest** from project root: `python3 tools/build_stage6_prototype.py && python3 tools/stage6_ux_smoke.py`.

This is a functioning **interaction prototype** and not a deployed game or production application scaffold. It does not constitute approval for framework, data synchronization, map engine or hosting decisions (Stage 7).

## 2. Provenance and truth boundary

- **Rounds 1–3** are wired to the exact curated Stage 3 source fixture, with 16 eligible territory labels each and pre-verified CLDR 49 source classifications. Country codes and names remain literal from that JSON. The result explanations distinguish **calendar and weekend *locale defaults*** from legal working time or residents' actual practice. The CLDR 49 values have NOT been re-ingested in this stage.
- **Rounds 4–5** are completely invented **fictional customs** for a 5-round flow test. They are explicitly called *Fictional Practice Round* in questions, results and atlas. They must never be deployed as real geography content.
- The map is a **schematic place-index layout** whose pins are NOT geolocated, true-sized, or placed in their actual countries. The map layer and disclaimer explicitly say this. This is an intermediate testing surface, **not** a true country polygon map. Natural Earth crosswalk/insets/overseas rules remain pending until Stage 9.
- No state persists after a page reload. The Personal Atlas and share preview are local-session examples, not an online archive. No login, analytics, leaderboard, ads, or backend.

## 3. End-to-end user flow

```
Opening poster
  ├── START EXPLORING → optional fictional tutorial
  │                          ├── tap A/C → Undo / Lock → BEGIN DAILY
  │                          └── SKIP → BEGIN DAILY
  └── SKIP INTRO ───────────────────────────────┐
                                                ↓
                  Round 1 → Select / Undo / Clear / Move / Zoom / List
                         ├── ≥1 claim → LOCK (no reconfirmation) → Result
                         └── SKIP (0 points) ────────────────→ Result
                                      ↓
                              Next rounds 2–5
                                      ↓
                         Final Atlas / Spoiler-free share
                             ├── inspect locked results
                             ├── COPY RESULT (with fallback)
                             └── REPLAY DEMO (explicit reset)
```

The main game intentionally uses **no timer** and has no covert second answer. The state machine only appends a completed round once, and results are immutable for the duration of the session. Completed results are inspectable from the final atlas without enabling any editing.

## 4. Input mechanics and interaction semantics

**SELECT mode:** the explicit default. Each eligible marker is a 44px button with accessible name including code, territory label and selected/result state. Tap/Enter/Space toggles its claim, and the same `Set` of selected codes drives the mirrored **candidate list** (`min-height:47px` controls), count, lock availability and feedback. While choosing, no truth colour appears.

**MOVE mode:** makes map pins inert while map gestures operate. Drag updates translated view; a two-pointer pinch updates zoom; plus/minus buttons operate for keyboard and alternative input. RESET returns to 100%. The list can continue to select places even when Move mode is active (explicit alternative). **Map gestures never modify claims.** `touch-action:none` is applied in Move mode, while Select mode allows normal page scrolling.

**Undo:** reverts the latest toggle and restores a cleared set too. **Clear:** is intentionally undoable. **Lock:** disabled for empty selections. **Skip:** remains available when zero are selected and commits a 0-point result. **Help:** scoring details modal, Escape exit and keyboard focus trap while open. **Results:** map pins and list buttons disabled; no accidental second attempt.

**Microterritories:** when actual geography is integrated, the list is a mandatory alternative to polygon hits. Current schematic pins are not a substitute for geographically faithful geometry, and their 44px layout has not established usability of dense real map areas.

## 5. Visual system applied

- Approved C1 heritage: oversized off-register condensed headings, coral printed hero, saturated cobalt evidence plane, ochre/yellow score ticket, high-contrast ink controls, textured paper/gouache. Materials are Stage 5 original procedural specimens embedded as lightweight portable source assets, not user reference photos.
- Carefully separated layers: **background textures are decorative**; candidate pins, result glyphs, text and outlines remain sharp. Map gameplay and result truth patterns are not distorted by faux print registration.
- Distinct **visual intensity**: maximalist introduction → restrained readable guessing → cobalt/gold reveal → collected atlas.
- A 1000px desktop view includes an original editorial framing panel; gameplay retains exactly the same mobile interactions and does not silently diverge.
- No audio, autoplay video, scroll-jacking, randomised motion, or nonfunctional dials. The CSS also honours `prefers-reduced-motion`.

## 6. Evidence and accessibility checks

**Browser-executed tests:** 107 assertions passed at 320 / 360 / 390 / 430 / 1000 CSS pixels using headless Chromium and Playwright `page.set_content` on the final standalone HTML. Includes: all 16 markers, select/unselect, list keyboard Enter, aria-pressed synchronisation, undo, clear/undo, mode isolation, drag, zoom/reset, score parity (802 reference; claim-all 0), actual CLDR fixture round, skip 0, complete 5-round session, exact round 1000, final share preview, immutable past answers, designed loading/unsupported/error/locked states, recovery, no JavaScript page errors, and no document-level horizontal overflow in sampled screens. `aria-live=polite` state announcements exist and change for key interactions.

**Important limits:** no voice-over/screen-reader participant, real user comprehension study, physical touchscreen device, automated accessibility scanner, browser/network loading, map-polygon accuracy or performance profiling on low-end hardware. The simulated error/loading panels demonstrate interface treatment; they do not verify actual service-error resilience.

## 7. Designed edge-case compositions

All reachable through topbar **UX STATES** / **STATES**:

| State | Behaviour | Recovery |
|---|---|---|
| Loading | explanatory skeleton + no misleading partial answer | Return to state gallery |
| Empty claim | lock visibly and programmatically disabled | Select a place or Skip |
| Unsupported data | question withheld rather than unknown classified as negative | Return; editorial validation required |
| Locked answer | edits unavailable, explanation remains readable | Read result; advance/review |
| Recoverable error | explicit descriptive error instead of blank map | Retry to state gallery without erasing in-memory game |

These are designs and controlled simulations, not verified production networking implementations.

## 8. Production acceptance criteria to carry forward

1. A geolocated real map needs accurate country shapes; use the exact territory classification, full polygons and special-case insets (Stage 9).
2. Validate keyboard map focus and screen-reader announcements with actual assistive technology (Stage 13).
3. Replace the two invented customs with source-backed publishable questions (Stage 11).
4. Use one true source-of-record for score calculations and round state; port reference cases and invariants to the future stack (Stages 7/10).
5. Preserve the original poster identity while commissioning richer painted illustration and sharper custom type (Stage 12).
6. Test minimum 320px and large-text reflow, plus practical thumb reach on physical phones (Stages 9/13).

## 9. Approval gate

**Ask only:** **Approve the 360px round flow and the separate Select / Move controls as the baseline UX, or specify one revision?**

**Do not begin Stage 7 until a clear owner approval.**
