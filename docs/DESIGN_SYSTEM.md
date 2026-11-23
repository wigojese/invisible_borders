# INVISIBLE BORDERS — C1 INK RIOT
## Stage 5 · Proposed visual system, interaction states and material rules

**Date:** 2026-11-23  
**State:** COMPLETE FOR OWNER REVIEW; **NOT YET APPROVED**  
**Authorised predecessor:** Owner explicitly approved `APPROVE STAGE 4 — C1`.  
**Boundary:** Static design-system assets and sample screens ONLY. Stage 6 interaction prototype and Stage 7 architecture remain locked until the owner approves Stage 5.

### Read this before reviewing

The visual direction is **C1 Ink Riot**, within the original **Direction C — Bold Cartographic Poster / The Typographic World**. The point is not to turn the game into a vintage map or an analogue machine. The point is to make *the page itself behave like printed geography*: monumental lettering, interrupted fields, expressive inks, rough material, a precise playable evidence layer, and a poster-to-reveal rhythm.

This document complements—rather than replaces—the original `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md` and the Stage 4 review. References #1, #2–3, #6, #7, #8, #9 are style guidance only. **None of the user's reference images are shipped as an asset**; no images have been traced or redistributed from them. All Stage 5 preview maps are deliberately schematic; the actual Natural Earth geometry join and proof review do not yet exist.

## 1 · Brand charter: eight constraints

1. **Type is a landscape.** Headlines must form space, not merely fill it; at least one surprising interruption in every major poster is authored rather than produced by a standard centred card.
2. **Map before decoration in gameplay.** When players need to select territories, the map is the central functional plane. Abstract geography, illustration, typography and stamp ornament are subordinated to it.
3. **Real ink, not an all-page noise filter.** Paper, coloured paint, halftone, pencil and evidence geometry are separate materials, made and applied separately.
4. **The strong style has quiet intervals.** The opening can shout; the round must let the player think; the reveal can be theatrical; the explanation must be effortless to read.
5. **Colour is editorial, not evidence.** Functional status always has redundant glyph, line and/or pattern treatment. Geographic classifications come only from approved source data.
6. **No stereotyped cultural symbolism.** Category imagery may show supported objects or simply abstract form; it must never pretend to illustrate what a country or culture is universally like.
7. **Mobile is not a cropped poster.** All essential action and reading material must fit or scroll naturally at narrow widths. A 48px control beats a clever 18px pictogram.
8. **The final product is a game, not a moodboard.** A visually interesting fake knob, decorative button or inaccurate map is not acceptable as production UI.

## 2 · Palette: two coral roles, three modes

### Brand tokens

| Role | Token | Value | Function |
|---|---|---|---|
| Neutral ink | `--ink` | `#20232A` | Text, outlines, strokes, buttons |
| Reading paper | `--paper` | `#F5E8CD` | Main pale stock |
| Reading bright | `--paper-light` | `#FFF4E0` | Dense reading and source areas |
| Hero poster coral | *decorative, untokenised specimen pigment* | `#E95539` | Large display fields only; don't use for 14–16px ink labels |
| Functional signal coral | `--coral` | `#EF624A` | Accessible claim fill, selected indicator, action accents |
| Cobalt | `--cobalt` | `#202F92` | Dramatic poster and reveal |
| Geography blue | `--blue-map` | `#173E85` | Game-map water/field |
| Score yellow | `--yellow` | `#F4C64D` | Action numerals, reward, hatches |
| Verified teal | `--teal` | `#12675B` | Confirmed answer with check glyph |
| White chalk | `--chalk` | `#FFFAEE` | High-contrast text on blue/teal |
| Paper gray | `--muted` | `#9B9281` | Inactive texture/legend |

**Design decision:** The original C1 poster coral (`#E95539`) is retained as large art pigment. We introduced a slightly lighter **functional coral** (`#EF624A`) because dark body text against the original fails the WCAG AA normal-text 4.5:1 requirement. This is a functional adjustment, not an abandonment of C1.

### Modes

- **Poster shock:** primarily one large coral field, cobalt interruption, minimal yellow; high-density lettering and cropped edges. Opening and selected interludes.
- **Playable atlas:** warm paper question panel; readable, exact cobalt evidence plane; signal coral on **claimed** regions; no granular texture directly under small map labels. Source line always separated from heading.
- **Revelation:** cobalt or deep teal ground; source-verified status map, large yellow score slab and explicit legend. Dramatic type never covers outcome, explanation or source.

**Contrast as tested locally:** ink/paper 12.96:1; ink/bright paper 14.43:1; ink/yellow 9.76:1; ink/functional coral 4.88:1; chalk/cobalt 10.71:1; chalk/map blue 9.77:1; chalk/teal 6.47:1. Selected functional coral vs map blue 3.16:1 and yellow vs map blue 6.31:1 as non-text distinctions. These checks apply to the named solid fills—not every semitransparent overlay or textured variation. Preserve an opaque text backing where required.

## 3 · Four typographic systems, not four font weight changes

Preview: `design/system/01_HEADLINE_SYSTEMS.html` and `design/system/previews/four_headline_compositions.png`.

**01 / THE MONOLITH — ruptured scale.** Monumental stacked lettering is bisected by a large physical pigment field; **BORDERS** is printed across it as a second oblique plate. Useful for branded opening and cover. Constrained to title/hero; no gameplay paragraphs placed on an angle.

**02 / THE RIP — paper interruption.** A question itself becomes the display subject: three separate lines collide with the diagonal cobalt field, while a much quieter italic aside appears in negative space. Useful for category previews and game-start notices. Avoid making the ordinary question text this dramatic during selection.

**03 / THE NEGATIVE — relief and absence.** A deep blue pigment plane, circular cartographic orbit and landscape-shaped cutouts cross the tall typography. Useful for reveal cards or chapter transitions. The compositional interference is limited to illustration, not result math.

**04 / THE LEDGER — repetition and disruption.** A measured field-note grid supports monumental fragmented type; one vivid oblique strip breaks the rhythm, with a contrasting editorial aside. Useful for collected atlas plates and special notices. Repetition should serve navigational hierarchy, not imply a fake map coordinate.

### Four font voices

| Voice | Actual Stage 5 preview choice | Weight, roles and restrictions |
|---|---|---|
| A. Monumental | **Noto Sans Display ExtraCondensed Black**, with browser-resolved Noto Sans Display | Display 40–110px depending composition; short, uppercase phrases only; deliberate line breaks, wide/low aspect fields; custom drawn treatment still to commission |
| B. Editorial | **EB Garamond italic** via browser styles; Georgia fallback | 2–8 word asides, serif disruptions, category subtitling, never source lists |
| C. Instrument | **DejaVu Sans Mono** | Source, counters, timestamps, coordinate/stamp labels; no tiny 9px essential metadata |
| D. Reading | **Inter** with Arial fallback | Normal explanations, prompts, accessibility labels, error copy, legal/source qualifications |

Installed local font metadata was inspected via `fc-match` and the Debian copyright records. **Noto, Inter, and EB Garamond have local OFL-1.1 licence records**. These preview pages do **not** bundle or redistribute any font files. Browser/device fallbacks may look materially different; production Stage 8 must choose legally hostable webfonts or a robust fallback and test actual rendering. Display type remains a proposed authored composition, not a final custom font deliverable. Georgian remains a later localisation/font coverage decision.

### Text-size contract (responsive target, not final measured accessibility)

- Major branded display: responsive approx. 54–104px on phone, only where lettering can crop harmlessly.
- Active question: ~31–38px on 320–390px screens, planned to preserve enough room for the map.
- Body/help: 15–17px, strive for 16px minimum in production.
- Essential source/technical captions: 13–14px minimum with room to wrap. Decorative-only micro ornament may be 10–11px, **but cannot carry essential information**.
- Stable score numerals: approx. 60–80px, tabular digits and source explanation adjacent.
- No all-caps full paragraphs. No slanting actual playable country names.
- Custom lettering can cut into *background illustration* but cannot obscure *question, label, score or answer*.

## 4 · Six original material specimens and their uses

Preview: `design/system/02_TEXTURE_SPECIMENS.html`. Source assets are original, reproducible procedural studies generated by `tools/build_stage5_system.py` at 640×640 and shipped as WebP. **They are not scans of handmade painter artwork.** Later illustration authoring remains required to reach the density and material subtlety of the reference images.

| Surface | File | Build strategy | Appropriate use | Forbidden use |
|---|---|---|---|---|
| Paper fibre | `paper_fibre.webp` | Warm uneven pigment, micro-fibres, faint stains | reading and field-note margins | reducing text contrast |
| Coral screen ink | `coral_ink.webp` | pigment cloud, sparse chips and rubbed spots | hero slabs, posters | actual selection outline |
| Cobalt gouache | `cobalt_gouache.webp` | layered blue field with discrete dry-brush marks | night reveal/graphic poster | fine country/coastline evidence |
| Yellow halftone | `yellow_halftone.webp` | printed dot matrix with local dot variation | reward, missed state auxiliary hatch | sole evidence encoding |
| Pencil hatch | `pencil_hatch.webp` | two angled manual-line densities | atlas marginalia, speculative sketch | proof of an actual boundary |
| Crisp geometry | `crisp_geometry.webp` | **untextured**, hard-edged vector-like line | map accuracy/control target | implied historical map depiction |

**Texture application pipeline:** (1) stage-set / large flat colour; (2) local paper or ink material; (3) an optional quiet stamp, slip or registration error; (4) true geometry and legible content on a clean, nonregistered plane. Never put a fixed full-page opacity/noise overlay above all text, map features and focus outlines.

**Perceived quality caution:** At actual phone scale the subtle paper fibres are useful, but the synthetic gouache/ink still lacks the painterly richness of the user-supplied examples. Stage 12 needs commissioned or original authored scene assets, improved pigment micro-detail and actual image-asset review. Do not represent these textures as final fine-art production imagery.

## 5 · Background families: when to use what

Preview: `design/system/05_BACKGROUND_FAMILIES.html` and `previews/background_families.png`.

1. **Poster shock / rupture:** deliberately interrupted cobalt slab, coral ink, a graphic orbit and a hand-set italic intervention; primarily opening and transitions.
2. **Cartographic stock / claim field:** minimum decoration within the exact evidence viewport; structure and ink at outer edges; purpose is reading, tapping and inspecting.
3. **Nocturnal reveal / illustrated interlude:** simple original layered rooftops with amber light; kept separate from source-derived geography. It is a secondary accent to C1 rather than switching wholesale to Stage 4 C3.
4. **Personal atlas / pencil collection:** routes and field-notes, giant type and a collected-stamp treatment; avoid identical card grids.

**Density arc:** high opening → moderate round → high feedback stamp → calm explanation. Repetition of the exact same background for every question would erode the identity.

## 6 · State grammar and map contrast

Preview: `design/system/03_FUNCTIONAL_UI_KIT.html`. The state palette is intended for source-backed **Claim & Lock** against a fixed eligible roster of 12–16 territories. No real-answer map is created by these examples.

| State | Surface | Redundant signal | Meaning and accessibility |
|---|---|---|---|
| Inactive | subdued gray / hatch | minus or no-interaction label | Not part of candidate roster; not tappable |
| Eligible (unclaimed) | pale paper | clean border + open ring | Candidate available to claim |
| Selected (before lock) | **functional coral** | diamond, firm outline; optional bright outside keyline | User's provisional choice; must allow undo |
| Correct selected (after lock) | dark teal | check ✓, solid fill | Source says yes and player claimed it |
| Missed correct (after lock) | yellow with dots | plus + | Source says yes; player did not claim |
| Extra claim (after lock) | coral with diagonal stripes | X | Player claimed, source says no |
| Uncertain | slate / stipple | ? and dashed stroke | Source gap or excluded geography; never silently treated as wrong |

### Separate player state from truth state

While guessing, do not expose correctness colour; the only relevant signals are **eligible**, **selected**, **inactive** and **inspect/focus**. Once locked, overlay source truth and apply **correct/missed/extra** labels, preserving the user's original claims for comparison. This helps ensure the game's visual flourish doesn't inadvertently reveal the answer.

**Design system rule:** The map renderer must use a crisp data layer, not a scratched halftone mask. For small islands, touch targets may be larger than actual geometry but **must never distort** the visual boundary or confuse which jurisdiction was claimed. Candidate list + inspect action required as a fallback when the small map cannot be tapped accurately.

**Caveat:** In the Stage 5 artwork these are cartoon markers/abstract shapes. Source truth will not be implemented until the approved map/data stages. The illustrative score `802/1000`, if shown, is explicitly labelled a sample.

## 7 · Basic UI components and hierarchy

- **Lock map:** near-black print slab with yellow uppercase type, minimum 48px height, obvious accessible name; use only when players can commit to an answer. Pressed has a 2px physical translation but no layout shift.
- **Undo:** plain paper with heavy outline and a short text label, at least 44px tall. Never icon-only in initial prototype.
- **Inspect / Clear:** secondary or destructive ink styles; clear must not become visually identical to lock.
- **Field stamp:** yellow/ink ledger, helpful context (round, source, claim count). Text should not be angled or below readable size.
- **Legend:** line + swatch + clear shape/glyph words: 'Correct', 'Missed', 'Extra'. Must survive grayscale and colour-vision impairment.
- **Score ticket:** strong yellow panel on reveal, correct numerical score generated by the approved scoring function and accompanied by a plain-language explanation. Design asset is not a calculated result.
- **Focus and state:** `:focus-visible` 3px visible outline offset beyond the element; keyboard order and status updates require proper Stage 6/9 implementation. Disabled must be programmatically disabled, not merely faded.
- **No fake dials or decorative haptic affordances.** Stamp motif is not a button unless it has a real action.

### Icon and ornament vocabulary

A small set of cartographic marks: numbered atlas plate, plus, cross, check, open circle, diamond, asterisk, dotted route, grid line, instrument tick, registration mark, jagged torn-paper edge. Use drawn marks at consistent stroke weights. **No generic human emoji silhouettes** and no icon replacement for actual text labels. Ornament may be misregistered; map feedback may not.

## 8 · Layout contract and mobile composition

Preview: `design/system/04_MOBILE_GAMEPLAY_360.html` and `previews/mobile_gameplay_320.png`, `mobile_gameplay_360.png`, `mobile_gameplay_390.png`.

- **Canvas:** phone width 320–430px examined for horizontal overflow; reference 360px artboard.
- **Top strip:** small brand and round counter on a dark field.
- **Question:** large condensed heading, red italic semantic accent, precise CLDR source and the type of convention being measured.
- **Map:** deepest blue, clearly bounded invented candidates; texture kept away from small numeric labels; selected colour distinct from map ground.
- **Lower strip:** count, reversible undo, dominant lock; help and source/caveat below. Actual interaction and pan/zoom are not present yet.
- **Layout responsiveness:** at 320px the nonessential side status is hidden; buttons remain 52px high and no horizontal overflow occurs. At 390px the same hierarchy receives additional width rather than increased visual clutter.
- **Future behaviour:** safe-area padding, sticky action behaviour, dynamic viewport heights, map focus/zoom and real device touch testing are Stage 6/9 tasks. These specimens are static HTML, not functional UX or an app.

## 9 · Motion and reduced-motion contract

Intent—not an implementation or measured runtime behaviour:

1. **Stamp lock:** ~160ms, one sudden snap plus a stable visual 'locked' state; do not rely on sound alone.
2. **Poster peel:** ~620ms once per reveal, a coherent unmasking of the source-data plane beneath the player's prediction; no fake chart values.
3. **Ink appear:** ~550ms for larger printed material to settle; answer geometry itself must be placed exactly at final coordinates immediately.
4. **Reduced motion:** eliminate peel/sweep; direct cut between two explicit states, with the same accuracy and description.
5. **No perpetual particle fields, no shaky textures, no scroll-jacking, no decorative 3D globe spin.** Camera movement should preserve location context.

## 10 · Accessibility and QA evidence

**Actually checked in Stage 5:**

- Solid-fill WCAG ratios in `tools/stage5_system_checks.py`: seven functional text pairs exceed 4.5:1; both tested non-text colour distinctions exceed 3:1.
- At 320, 360, 390, 430px mobile widths, no document horizontal overflow in the static gameplay specimen.
- Actual browser-rendered images produced in headless Chromium via Playwright `page.set_content`, no JavaScript page errors in checked previews.
- Buttons in inspected specimen layouts meet a minimum 44px height; the gameplay pair is 52px high.
- Six different texture sources exist at 640×640, each compressed WebP; separate material identities are visible at actual preview scale.
- Three installed local font-family licence records checked; no `.ttf`/`.otf` files shipped in the project.

**Not yet checked/implemented:** real screen-reader user task, keyboard map operation, colour-blind simulator/real users, 200% text zoom reflow, sunlight/outdoor usability, handset performance, browser font availability on user devices, accessible announcement of changing scores, accurate natural-earth geometry, source-data join, live touch exploration, real device screenshots. These cannot be marked as passed. `font-stretch` availability and exact fallback widths need a production device font pass.

## 11 · Explicit design critique and known weak points

- **The type is strong but not yet custom-lettered.** Four compositions are structurally distinct, yet production art direction needs manual refinements to letter contours and negative space.
- **The hand-painted richness is still behind the user's references.** Procedural studies show material roles, not the ultimate sophistication of gouache, colour pencil and layered theatre.
- **The diagrammatic map is not geography.** It must never be sent to users as an actual source-derived answer.
- **Tiny candidate markers are visible illustrations, not 44px click targets.** They must later receive accessible hit regions and list alternatives.
- **The composed mobile screen gives the question substantial space.** Actual gameplay testing should assess whether the map needs more height; don't assume this layout is final.
- **The dark cobalt state is saturated.** Repeating five loud reveals may cause fatigue; test with the full five-round sequence rather than one attractive screenshot.
- **CLDR convention naming is precise but not itself exciting.** Later editorial stage should develop compelling explanatory copy without weakening truthfulness.

## 12 · What's included in `/design/system/`

- `tokens.css` + `tokens.json` — implementation-neutral visual decisions, no framework chosen.
- `01_HEADLINE_SYSTEMS.html` — four different typographic compositions.
- `02_TEXTURE_SPECIMENS.html` — six material swatches plus texture policy.
- `03_FUNCTIONAL_UI_KIT.html` — 7 state specimens; focusable controls, tags, score exemplar and legend.
- `04_MOBILE_GAMEPLAY_360.html` — 360px mobile game composition (fictional map, static UI).
- `05_BACKGROUND_FAMILIES.html` — four different intended background families.
- `INDEX.html` — entry page linking specimen pages.
- `assets/*.webp` — 6 original procedural texture materials, no font files or supplied reference photos.
- `previews/*.png` — visual browser output for comparison.
- `previews/render_checks.json` + `system_checks.json` — measured test results.
- `tools/build_stage5_system.py`, `build_stage5_backgrounds.py`, `render_stage5_system.py`, `stage5_system_checks.py` — reproducible generation and checks.

The Stage 5 files are **proposed**, not yet binding art direction. Production app code, an npm project, interaction flow and actual map integration are explicitly deferred.

## 13 · Reproduction and approval gate

From the project root:

```bash
python3 tools/build_stage5_system.py
python3 tools/build_stage5_backgrounds.py
python3 tools/render_stage5_system.py
python3 tools/stage5_system_checks.py
```

The generated specimen pages embed their material samples for robust standalone HTML review. CSS/JSON tokens are the reusable implementation-format contract. Headline typography and illustration are review specimens that need production polish.

**ONE FEEDBACK QUESTION:** **Approve C1's four lettering compositions, six material surfaces and seven functional map states for implementation—or specify one revision?**

**STOP. Stage 6 remains locked until explicit owner approval.**
