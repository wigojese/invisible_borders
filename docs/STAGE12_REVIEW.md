# Invisible Borders — Stage 12 Review

**Date:** 2026-11-23  
**Status:** DELIVERED FOR OWNER REVIEW, NOT APPROVED  
**Previous gate:** Stage 11 explicitly approved by owner.  
**Approved art basis:** Direction C → C1 Ink Riot, balancing source-exact map geometry with a bold illustrated poster identity.

## 1. Owner-reported legibility defect: corrected

The provided screenshot showed country names nearly disappearing against cream selection buttons, with Undo and Clear labels above the list also barely visible. This was a genuine state/contrast bug, not a minor subjective design preference.

**Source repair:** `src/geography/geoLab.css` now gives the list, roster counters, country names, secondary text and Undo/Clear buttons explicit dark ink. It also supplies readable disabled controls and keeps selected states legible, instead of inheriting a parent's inappropriate palette. The Stage 11 standalone HTML was patched as well, so its original review link also contains the fix. Stage 12 further corrects the disabled Lock button.

**Regression:** 12/12 small-text/control contrast combinations passed at 320, 390, 430 and 854px with a minimum sampled contrast of **6.52:1**. This is not a comprehensive site-wide WCAG audit. The selector remains keyboard accessible; focus is restored after a selection redraw in the standalone preview.

## 2. Artistic changes (original assets)

Two original authored illustrated environments created with `tools/generate_stage12_art.py`. The source SVG files are preserved and the textured WebP versions are reproducibly rasterised; no external art, images or fonts have been redistributed.

| Asset | Use | WebP size |
|---|---|---:|
| `public/art/stage12_city_tram.webp` | Home poster illustration and “weekend/social clock” field band | 103,862 bytes |
| `public/art/stage12_landscape.webp` | Calendar field band and personal Atlas plate | 80,436 bytes |
| **Combined WebP** | Entire added illustrated asset payload | **184,298 bytes (~180 KiB)** |

The new opening has a night city, red tram, moon, calligraphic route, uneven window shapes and cartographic marks. The other background uses overlapping coloured landscapes with print-like grain and deliberate atlas marks. **Both are fictional, non-scored decorative artwork**, never used to determine a country's factual status.

**Important artistic critique:** These are more authored and narratively specific than the flat geometric shapes of Stage 11, but still cleaner, more vector-like and less hand-painted than the owner's richest reference illustrations. Their print texture is baked, rather than a generic noise overlay across the whole UI. They are strong enough to test as visual direction, not a claim of final award-winning illustration craftsmanship.

## 3. Before vs after — what changed?

| Dimension | Stage 11 baseline | Stage 12 review |
|---|---|---|
| Country roster | Pale labels on pale surfaces in the reported screenshot | Explicit dark 13–16px labels, clear selected/result text |
| Disabled actions | Inherited/low-contrast styling | Explicit readable disabled Undo/Clear and Lock |
| Home illustration | Flat, abstract polygon world | Original night-city/tram editorial illustration |
| Category treatment | Identical map-frame tone across questions | Two brief illustrated subject strips: calendar landscape and weekend city |
| Answer reveal | Static score/result panel | Short entry stamp, score rise and ink-fill transitions |
| Personal Atlas | Essentially text-focused scored card | Collected printed illustration plate, category-relevant image |
| Map geometry | Exact paths within *legacy lower-resolution preview* | **Unchanged**, no art overlays on scored boundaries |
| Accessibility | Keyboard list, reduced motion largely inherited | Focus restoration in offline demo, forced-colour smoke and targeted contrast rules |

**Visual comparison:** `design/stage12/previews/before_after_hero_360.png` and `before_after_hero_1000.png`. Actual Stage 12 screens and data states in `design/stage12/previews/`. Screenshot highlights may catch transitional animation unless captured after its ~500ms completion; motion is not used to convey a result alone.

## 4. Motion and readability rules

- No page scroll-jacking, pulsing buttons, confetti loops or random animation.
- The strongest motion is the **answer-lock reveal**, capped at about 500ms; graphics do not obscure text, maps or buttons.
- `prefers-reduced-motion: reduce` disables the stamp, score and ink animations.
- Forced-colours fallback preserves selectable buttons and their ARIA pressed state; a full assistive-technology audit is still open.
- Practical typography uses source text at reading size, separate from spectacular headline lettering. Decor never overlaps factual country paths.
- Tiny-country fallback markers and their explicit labels remain mandatory in the prototype; full 1:50m coverage is *not* complete.

## 5. Tests and honest status

- **72/72** Stage 12 standalone browser checks, across 320, 360, 390, 430, 854, 1000 and 1440px (selection, reveal, category band, DOM state, overflow, zero browser exceptions).
- **9/9** additional checks: repeated keyboard Space toggling (after restoring focus), disabled Lock readability, five-round completion, collected Atlas, reduced/forced colour state. This run's preview uses simulated local storage; it does not prove real production-origin persistence.
- **12/12** targeted measured contrast pairs; minimum **6.52:1**.
- **9/9** TS/TSX source files transpile with the installed TypeScript runtime; this is *not* a compiled application build or full typecheck.
- **`npm run build`: FAILED** — npm dependencies (React, JSX typings, Node types, Vite) are not installed in this execution environment. This remains a mandatory release blocker.
- Source assets total **184,298 bytes** in WebP form. No trustworthy real-device frame rate or network load measurement has been made; those must be measured in Stage 13.

## 6. Mandatory release blockers — none resolved by artwork

1. Approved official Natural Earth **1:50m v5.1.1** data and verified production geometry (legacy lower-resolution preview remains).
2. Verified CLDR-to-geometry country/territory crosswalk, edge cases and disputed region policy.
3. Successful npm install, production TypeScript typecheck, React/Vite build and compiled E2E.
4. Raw CLDR 49 source ingestion and checksum, independent editor review and sign-off for all five questions (including the two newer rounds).
5. Real-device screen-reader/performance testing, non-calendar questions and real rotating Daily publication.

## 7. Stage gate

**Approval question:** “Approve Stage 12 artwork, visible labels, and reveal motion at mobile scale?”

Do not enter Stage 13 until the owner explicitly approves. Revision requests remain within Stage 12.
