# Invisible Borders — Stage 4 Visual Direction Review

**Date:** 2026-11-23  
**Status:** COMPLETE FOR OWNER REVIEW · **NOT APPROVED**  
**Authorised predecessor:** Stage 3 approved by explicit owner message `APPROVE STAGE 3`  
**Binding parent:** Direction C — Bold Cartographic Poster / Typographic World  
**Stage 4 goal:** Pick **one** of three subdirections inside Direction C. Do not enter Stage 5 without explicit owner approval.

## 0 · What was actually built

Nine **static, local HTML art compositions** (three at a 390 × 844 pixel viewport for each direction) and nine **rendered 390 × 844 screenshots**. Three 3-screen comparison sheets and authentic seeded procedural speckle/fibre texture images are included. There is a locally viewable comparison gallery at `design/explorations/STAGE4_COMPARE.html`. Source and screenshot regeneration scripts are in `tools/build_stage4_visual_explorations.py` and `tools/render_stage4_comps.py`.

The triptychs are:

- `design/explorations/C1_Ink_Riot__triptych.png`
- `design/explorations/C2_Printed_Instrument__triptych.png`
- `design/explorations/C3_Night_Poster__triptych.png`

Every direction uses the **same factual premise** from Stage 3: Unicode CLDR 49’s *default first day displayed on a calendar*, not the legal or universal start of a workweek. **All drawn maps, plotted points, filled regions, classifications and result scores in the art comps are illustrative**, not actual geographical answers or a computed score from the Stage 3 pilot. The real shape/code join remains blocked, and there is no working game in Stage 4.

### What you should inspect

For each triptych, read in sequence: (1) opening: does this look like a recognisable original publication? (2) gameplay: is the map clearly the primary interactive object? (3) reveal: can you read success/failure and the source caveat without searching? See the original screenshot at native resolution, not solely a downscaled contact sheet.

## 1 · C1 — Ink Riot

**In one sentence:** a radically large, offset-printed geography poster that becomes a tactile map game when peeled open.

### Identity and reference connections

This is the purest translation of the chosen **Direction C**: overscale type, cut-off edges only where nonessential, poster slabs, saturated coral/cobalt/yellow, register-like marks, sharply defined land fragments. Reference #8 informs ornamental flat composition; reference #7 suggests dense discovery spreads; the chunky hand-painted energy of reference #1 should appear in more developed illustration work.

### Typography

- **Primary**: heavyweight, extreme-condensed display with hand-altered counters/terminals proposed for Stage 5. Current comps are approximations using installed Noto Sans Display / Impact fallback; **no custom font is bundled or approved**.
- **Secondary**: italic editorial serif in short punchy lines such as *Sunday?*, visually cutting into the rigid poster geometry.
- **Information voice**: precise mono source stamps, coordinates, counter and proof labels; body text should remain modern legible sans.
- **Compositional rule**: oversized type may cross decorative continents on an opening poster, but **never** obstruct selectable areas or question copy in a live round.

### Palette behaviour

- Pigment coral / `#ED5639` for opening brand statements and selection-energy cues.
- Dense cobalt / `#1F2985` and `#14388F` as map and reveal grounds.
- Paper cream / `#F1E3C7` and `#F9EED9` for readable gameplay questions and factual explanations.
- Golden yellow / `#F2BA42` for the score stamp and decisive controls.
- Coal black / `#211F25` for high contrast and deliberately unsoftened interface shapes.

Do not apply equal amounts of all colours to every screen. Sequence: screaming opening → calmer readable cream/map interaction → theatrical saturated reveal.

### Texture stack

Ink pigment wear, substrate fibre, slight letterpress imprint, large offset colour blocks, limited torn/stamped elements. Art may include registration offsets; **data boundary linework must remain perfectly registered**. The current screenshot grain is subtle and the backgrounds are simpler than the user’s rich supplied illustrations: Stage 5 must create larger, materially layered motifs and test them at 1× resolution rather than add global noise.

### Background families and interaction framing

- Opening: striking solid poster with irregular geographical collage and a large stamp-like begin action.
- Gameplay: quiet warm paper question panel above a cobalt map. A heavy yellow/coral border separates hand-made material from accurate interaction layer. The candidate/selection counter is a compact editorial strip.
- Reveal: cobalt takes over, giant headline hits, an illustrative print map exposes claim/miss/extra status, the score is a physical golden poster ticket.

**Reveal signature:** map layer peels away, an exact registered evidence layer emerges, yellow score ticket snaps into place; no random confetti or decorative spinning map.

### Serious shortcomings

1. The current launch hero is almost too clean for the supplied visual references; it **still needs original illustrated motifs** and more interesting print imperfections.
2. The geographic drawing is visually clear but **not a source-verified geographical map**.
3. At native size, the tiny source stamps and legend are below the desired 12–14px functional-label range; enlarge them in Stage 5.
4. The visual energy may fatigue players after a few rounds if every screen is equally loud.
5. Specific colour/pattern combinations need colour-vision, WCAG and sunlight/mobile checks before production.

**Estimated art cost:** medium-high (custom lettering, illustrated assets, careful print textures).  
**Mobile risk:** medium-high (copy pressure, bright colour density, tiny legends).  
**Strongest feature:** recognisable identity at thumbnail size.

## 2 · C2 — Printed Instrument

**In one sentence:** an eccentric but functional cartographic receiver, resembling a beautifully illustrated analogue machine with playable geographic readouts.

### Identity and reference connections

Reference #9 is the most direct inspiration: detailed audio hardware, tiny printed settings, sliding panels, measurement dials, apparatus surfaces. The composition remains Direction C through bold poster headings, deliberate typographic proportions, blocky colour planes and visibly printed materials, rather than a standard dark dashboard.

### Typography

- Giant compressed wordmark within a mechanically framed sign, partly italicized and deliberately off-axis.
- Mono readouts and small caps as legitimate instrument labels; numerical selection counters get fixed-width digits.
- The question is set in a crisp utilitarian compact display on a warm muted LCD-like inset, with enough line spacing for quick reading.
- **Risk**: faux hardware can lead to too much identical all-caps mono copy; keep sentences in a readable secondary face in implementation.

### Palette behaviour

- Deep botanical machine green `#264036` / `#172F28` as housing.
- Sage `#C6C7A4` / `#ADC4A6` as map/LCD planes.
- Calibrated yellow `#F2BA45` and `#F6CB54` for primary action and rewards.
- Rust orange `#E56C34` for signal/secondary controls.
- Near-black `#142C25` for visible seams and frame boundaries.

### Texture stack

Painted metal finish, finely scratched glass, faded screenprint, matte dial caps, dense paper fibre, slight machined imperfections. Mechanical surfaces can carry patina, but **text, hit areas and answer geometry cannot**.

### Background families and interaction framing

- Opening: a field device in a frame, with map in a display and the start control clearly labelled.
- Gameplay: three nested functional levels—question screen, geography scan, calibration/counter, with a large yellow submission bar.
- Reveal: a data replay display with truth map, explicit point total, method label and compact provenance.

**Reveal signature:** sequentially expose the live selection overlay and the source layer through a calibrated scan; the counter steps to a final reading, without implying a physical measurement of cultural behaviour.

### Serious shortcomings

1. The instrument framing consumes valuable 390px width and might leave too little room for real country borders or islands.
2. Several labels in the current mockup are too small, especially at a genuine mobile size.
3. The device metaphor could slip into generic retro-tech nostalgia unless custom graphics, mechanical iconography and asymmetry are pushed further.
4. Dials must eventually correspond to actual usable functions. Fake controls are not acceptable in the game.
5. Full-screen dark/sage treatment risks visual monotony across a five-question session.

**Estimated art cost:** medium-high (hardware surfaces, UI states, precise layout) but lower long-run illustration cost.  
**Mobile risk:** medium (map is framed smaller, some small labels).  
**Strongest feature:** clear control-to-data hierarchy.

## 3 · C3 — Night Poster

**In one sentence:** a mysterious hand-painted nocturnal travel book, with each round revealing a second map beneath a lived-in city.

### Identity and reference connections

Directly inspired by the user’s red-tram illustrations (#2–3), especially layered rooftops, grainy dusk skies, amber-lit windows and very narrow monumental headings. It retains Direction C through poster-scale titles and graphically separated map planes, but places the emphasis on art direction rather than pure pigment shock.

### Typography

- Tall, theatrical compressed uppercase, editorial letterpress offsets, headings with significant architectural presence.
- Short italic storybook serif as a quiet contrast.
- Technical monospace restrained to plates, source dates, claims and legends.
- The reveal headline has to be aggressively shortened or composed differently on mobile; long emotional sentences can displace the data explanation.

### Palette behaviour

- Indigo-black `#121D34` and blue-charcoal `#1E2535` as night ground.
- Dusk burgundy `#4A344A` / `#8D4B51` for painted atmosphere.
- Paper beige `#EAD5B7` / mauve cream `#D7B6A3` as luminous playable map and question inset.
- Amber `#E5A953` and theatrical coral `#E76E61` as selective light/signal accents.

### Texture stack

Granulated painted night sky, dry pencil roof outlines, irregular gouache in lit windows, tinted-paper masks for questions, oversprayed lettering. Every environmental material must be designed independently rather than one global digital grain filter. Gameplay map and selected country outline should remain crisp.

### Background families and interaction framing

- Opening: a city rooftop night scene and red-orange tram against the oversized wordmark.
- Gameplay: a paper note apparently pinned over the dark world with the map occupying the central protected frame.
- Reveal: a glowing cartographic plate and amber numerals, with a short source explanation.

**Reveal signature:** windows and lights fade, the scene flattens into a cartographic print, actual geographic pattern appears behind an instrumental claim overlay. Illustrative city scene may not give away the answer.

### Serious shortcomings

1. The opening illustration is currently **simple SVG geometry**, not yet the rich narrative gouache of the original reference; it should not be oversold as a finished painterly art direction.
2. Persistent dark layouts and large headings reduce space for the game; large reveal copy was initially clipped and had to be reduced.
3. The storyline may feel misleading if a city illustration seems to encode an answer that should represent many distant regions.
4. Evening colour treatments may be too dark under bright outdoor mobile conditions.
5. Complexity of maintaining many scene-specific painted backgrounds would be substantial and may overload a simple daily game.

**Estimated art cost:** high (multiple illustrated environments, dark/light legibility).  
**Mobile risk:** high (vertical stack, brightness, result explanation below the fold).  
**Strongest feature:** mood and emotional memorability.

## 4 · Critical comparison (editorial judgement, not user-test statistics)

Score from 1–10. High = stronger, except **technical cost and risk** are described separately.

| Dimension | C1 Ink Riot | C2 Printed Instrument | C3 Night Poster |
|---|---:|---:|---:|
| Originality / recognisability | **9** | 8 | 8 |
| Typography as identity | **9** | 7.5 | 8 |
| Background sophistication *in the actual comps* | 6.5 | 7 | **7.5** |
| Tactile / material richness *in the actual comps* | 6 | **7.5** | 6.5 |
| Current gameplay map readability | 7 | **8.5** | 7 |
| Mobile practicality | 7 | **8** | 6.5 |
| Level of completion versus user’s references | 6.5 | 7 | 6 |

**Do not interpret these as objective scores.** They are a severe comparative critique based on the nine actual artefacts, not a research result. None of the three is yet as nuanced in illustrative texture as the nine supplied references; that is a required Stage 5/12 art-development goal, not something to hide.

### Recommendation

**Choose C1 Ink Riot as the single branded visual foundation**, with an explicit *usability constraint*: its functional map controls must achieve at least the clarity shown in C2. This **does not mean combining the three concepts into one uncontrolled hybrid**. C1 remains the visual language; C2 only supplies a benchmark for legibility and the disciplined status/control rhythm.

Why: the original owner feedback was that the atlas looked unoriginal and that background texture, lettering and distinctive image composition were too simple. C1 addresses that critique most directly and corresponds to the selected Direction C's central promise. But the current comps must be treated as **first art-direction proof**, not production quality.

If the owner values an instrument-like game mechanism more than dramatic editorial individuality, choose C2. If the owner values atmospheric painted storyworld and is willing to fund more illustration, choose C3. All three remain viable only after further work.

## 5 · Immediate next-stage design acceptance tests (NOT authorised yet)

After explicit Stage 4 approval, Stage 5 should:

1. Present **four** unmistakably different display-type compositions for the selected subdirection, not simple font swapping.
2. Show texture micro-crops for gouache, printed fibre, misregistration and crisp data linework, with user-original artwork or licensed assets.
3. Demonstrate real mobile reading sizes; 12–14px for essential map captions, 15–17px for explanatory prose; actual 320px and 390px responsive layouts to follow.
4. Define true selected/correct/missed/extra/uncertain states using colour **and** distinguishable shapes or hatch patterns.
5. Keep world/country polygons mathematically accurate once Stage 9 implements the map, never use the schematic illustration as answer data.
6. Test typography licensing and render actual English content. For future Georgian copy, assess script support separately.
7. Audit the interactive playing screen in bright light, reduced motion, 200% zoom and accessibility modes at a later UX implementation stage.

### Explicit stage gate

**Question:** Approve **C1 Ink Riot**, **C2 Printed Instrument**, or **C3 Night Poster** as the foundation—or request a specific visual revision?

**Accepted approvals:** `APPROVE STAGE 4 — C1`, `APPROVE STAGE 4 — C2`, `APPROVE STAGE 4 — C3` (or equivalent unambiguous wording). A bare preference without approval does **not** unlock Stage 5.

**STOP. Do not begin Stage 5, choose a final font, implement a map renderer, or build production app code.**
