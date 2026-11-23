# Invisible Borders — Stage 1 Product Brief

**Status:** PROPOSED · owner approval required (`APPROVE STAGE 1`)  
**Date:** 23 November 2026  
**Direction:** C — Bold Cartographic Poster / The Typographic World (binding)  
**Stage:** 1 of 14 · product and audience only; **not** game-rules or implementation approval

## 1. One-sentence playable promise

**Find the rules and habits that divide the world in unexpected ways: choose which countries share a documented convention, make the smallest defensible claim, then watch the hidden geographical pattern emerge.**

**Player-facing opening line (proposal):** *“The world has borders nobody draws. Can you find them?”*

**Product differentiation:** Most geography quizzes ask *which country is this?* This game asks *which places belong to this overlooked pattern—and how many are you willing to claim?* It measures geographic reasoning and selective confidence, then uses a striking map-based reveal to explain the rule. This is a differentiation strategy, **not a verified novelty or market-exclusivity claim**.

**What the experience is NOT:** not a Google Maps clone, flag quiz, political-border drawing exam, lesson plan, unverified cultural-stereotype quiz, speculative AI fact generator, or merely a poster gallery with decorative buttons.

## 2. The audience and experience target

**Primary:** curious, visually motivated casual players ~13–35, without requiring specialist geography knowledge. Comfortable with a phone browser and short daily games; drawn to surprising facts and unusual design.

**Secondary:** older general-knowledge players, word-game fans, map-game fans, and teachers using a single round as a discussion prompt. A classroom-specific mode is **not** in the MVP.

**Initial language proposal:** English, with text stored for future localisation. English is an assumption from the master prompt, not an explicitly approved launch-language decision.

**Typical device:** mobile web at 360–430 CSS px. One-handed operation is a goal, not a reason to make fine map targets impossible. Desktop supported; no native mobile application in the pilot.

**Tone:** a little irreverent in headlines; exact and well-qualified in factual claims. Each reveal should produce “I never knew that” rather than “I got a school question wrong.”

**Session hypothesis:** five rounds in approximately 3–6 minutes, with no forced account or social interaction. One question visible at a time. The first session includes a <30-second guided, fictional-data teaching moment; exact pacing and tutorial status require testing.

### Primary player motivation

1. **Prediction:** I think I can spot the pattern.
2. **Commitment:** Can I be precise without overclaiming?
3. **Surprise:** Oh—that border runs through places I didn't expect.
4. **Learning:** Why? What defines this pattern, and how reliable is the map?
5. **Return:** What hidden map will appear tomorrow?

A purely aesthetic reward cannot substitute for a meaningful decision in step 2.

## 3. Exactly three launch-category candidates

| Criterion | A — **Everyday Conventions** (recommended) | B — **Language & Script Geography** | C — **Physical Patterns & Climate** |
|---|---|---|---|
| Sample question | “Where does the week conventionally start on Sunday?” | “Where is a particular script recorded as a principal writing system?” | “Where does average annual rainfall exceed a fixed threshold?” |
| Interesting reveal | Human systems vary across political geography | Writing practices extend across and within states | Climate shapes cross political lines |
| Evidence starting point | Unicode CLDR week conventions; IANA time-zone rules; independently validated traffic-side datasets | Unicode CLDR territory/script context; specialist language atlases; locally qualified evidence | WorldClim gridded climate normals; documented calculation and time period |
| Fit to country-claim map | **High** when territory defaults / jurisdictional rules are clearly defined | Medium/low: languages overlap; country-wide labels can be misleading | **Low**: continuous data require cells/contours or an explicitly defined threshold and area standard |
| Variety in 5 rounds | High *if* distinct verified clock, calendar, and mobility questions survive research | Medium; survey and classification caveats | High; would require a different interaction/answer-geometry system |
| Data and editorial risk | **Medium:** versions, subnational exceptions, territory mapping, legal vs preferred convention | High: multilingualism, minority languages, classification disputes | Medium-high: raster size, scale, time-window interpretation |
| Art-direction potential | Extremely strong: time dials, mechanical scales, technical type, giant map posters | Extremely strong: typography becomes part of map | Strong: textured landforms and contour animations |
| Stage 1 recommendation | **SELECT FOR PILOT** | Later, after survey/data validation | Later, with a continuous-geography mechanic |

**Why A wins for a first pilot:** A discrete country/territory-claim interface can have coherent rules across multiple questions. Versioned sources exist for week conventions and local-time rules, while reliable country boundary geometries are available. A can also make more vivid posters than a list of capital cities. However, the actual availability of **five research-verified, visually interesting, uniformly fair rounds** is **not yet demonstrated**; Stage 3 must validate the content and may force a return to this decision.

**Critical distinction:** “Default convention recorded in CLDR” ≠ universal practice or legal requirement. “IANA representative time zones” ≠ a ready-made country polygon or an exact enumeration of every statutory exception. The product must specify dataset, definition, time, country/territory policy, and exceptions for every round.

## 4. Recommended MVP: category A — Everyday Conventions

### Round subject family (conceptual pipeline, NOT approved questions)

- **Clock borders:** unusual minute offsets, seasonal clock changes, local-time regimes and their discontinuous geography.
- **Calendar borders:** recorded first day of the week, date/locale conventions that differ by territory.
- **Movement borders:** which side traffic ordinarily uses, based on validated sources and defined jurisdictions.

These are **one player-facing category**, *Everyday Conventions*, because each concerns the seemingly ordinary systems that change when you cross a border. Avoid a broad “everything cultural” catalogue. For the initial daily set, balance the subthemes *if* they pass source and data-quality review.

### Eligible units and scope — proposal, not mechanics approval

- Global map, countries/territories according to a declared and consistent geographic model.
- A question must always state whether it concerns *the whole territory*, *the default convention*, or *at least one represented locality*.
- Subnational exceptions cannot quietly be scored as if national conventions were uniform. If a topic cannot be represented faithfully using country claims, postpone that round or use a separate explicitly designed regional mode later.
- Disputed political status, islands and microterritories require clear map and editorial policies later. Do not imply that dataset labels determine political legitimacy.

### Example copy language, not yet final

- **Question:** an exact, short, testable proposition.
- **Instruction:** “Claim the places that fit.”
- **Decision explanation:** “Every extra claim might help—or cost you.”
- **Lock button:** “LOCK THE MAP.”
- **Reveal:** one bold editorial statement + actual extent + player overlap/misses + source and caveat.
- **Next:** “NEXT BORDER.”

This is **microcopy exploration**, not an approved scoring rule or UI.

## 5. Three end-to-end user journeys

### Journey 1 — First play: “I can do this without knowing every country”

**Entry:** A powerful typographic landing poster; a short message about invisible geography and one CTA. No pop-up marketing or permission request.

**Onboarding:** A tiny *fictional-world* example teaches claim/unclaim and reveals why blindly claiming everything is risky. Clearly marked “practice / imaginary map”. A simple skip is available once the interaction is understood. The player never mistakes fake data for geography.

**Question 1:** A specific everyday-convention prompt appears with a muted but legible world map. Player considers which places fit, claims a few regions, checks a tiny claim ledger and commits. Difficulty must allow a casual player to make a reasoned guess even without exact knowledge.

**Reveal:** A printed layer seems to split, revealing the researched map. The guessed countries remain outlined; misses and excess claims are differentiated without relying on colour alone. The explanation tells the player what this border means, its source and important exception.

**Next:** Clear score/progress and an optional concise “why?” expansion; one tap brings the next round. After five rounds a shareable, spoiler-free result and a locally saved atlas plate appear.

**Desired feeling:** surprise → manageable challenge → discovery. Not shame or expertise gatekeeping.

### Journey 2 — Returning daily: “I want the new map”

**Entry:** The numbered daily atlas plate and last locally stored result are visible. If a new daily set exists, one dominant Play action starts it. No compulsory registration. The user may continue an interrupted locally persisted round if supported by the approved rules; this is still a Stage 2 implementation decision.

**Play:** Skip the instruction once familiar. Similar interface grammar, but different visual compositions or contextual art across the five prompts. No repeated 10-second celebrations between questions.

**Finish:** A five-mark result strip, personal atlas entry and spoiler-free sharing text/image. The reveal remains re-readable after completion. Clear next update time; no artificial alarm or manipulative streak penalty.

**Desired feeling:** reliable short ritual + one surprising insight.

### Journey 3 — Disappointed or wrong: “The game explains the loss, not just the score”

**Trigger:** The player selects almost every country or misses a group of small island territories and gets a disappointing result.

**Recovery:** The reveal breaks down claim accuracy; the player sees the correct map, where they overclaimed and what they missed. No snarky failure language. A small inset or searchable list handles hard-to-tap islands; factual note explains genuine exceptions or incomplete data.

**Continuation:** Player can inspect the reveal at their own pace and proceed. No forced ad, no prompt to buy lives, no ranking humiliation. In a future practice mode, replay may be allowed; the shared Daily's scoring integrity remains consistent.

**Desired feeling:** “That was a fair challenge; now I understand it.”

## 6. Product flow (Stage 1: behaviour only)

```text
      ┌───────────────────────────┐
      │  HERO / TODAY'S PLATE     │
      │  poster + one clear start │
      └─────────────┬─────────────┘
                    │
                    ▼
         FIRST PLAY? ── no ───────┐
              │ yes               │
              ▼                   │
       FICTIONAL PRACTICE         │
         (brief + skippable)      │
              └─────────┬─────────┘
                        ▼
             ┌─────────────────┐
             │ ROUND 1 OF 5    │◄───────────┐
             │ question + map  │            │
             │ claim + lock    │            │
             └────────┬────────┘            │
                      ▼                      │
             ┌─────────────────┐             │
             │ REVEAL + WHY    │             │
             │ + source        │             │
             └────────┬────────┘             │
                      │                      │
                MORE ROUNDS? ─ yes ──────────┘
                      │ no
                      ▼
             ┌─────────────────┐
             │ FINAL ATLAS     │
             │ + spoiler-free  │
             │ result/share    │
             └─────────────────┘
```

### What not to copy from other games

- Do not depend entirely on rote place-name recognition (usual flags/capitals/outlines).
- Do not use Gazillion's date sliders or pixel dinosaur; preserve only the strategic principle of risk and precision.
- Do not demand freehand territory drawing when the question has discrete country-level answers.
- Do not hide uncertainty behind a glamorous animation or a fake citation.

## 7. Two representative sample round stories — DESIGN EXAMPLES ONLY

These are **proposals for Stage 3 research**, not production questions or confirmed country-answer lists.

### Sample round 01 — “When does the week begin?”

**Proposed question:** “Which countries and territories have **Sunday** as their default first day of the week in the selected Unicode CLDR release?”

**Interpretation:** A territory-level *locale data convention*, not a declaration that every citizen or government observes Sunday as the beginning of a week. **Source to assess:** Unicode CLDR `weekData.firstDay` for a specified release, with explicit treatment of fallback values and code mapping.

**Player action:** Click/tap places they believe fit. Locked country outline becomes the player's hypothesis.

**The reveal:** The map's neutral typography splits into two competing columns—SUNDAY and MONDAY—while sourced regions fill with a bright printed ink. An annotated example shows that calendrical conventions change between neighboring regions.

**Editorial twist:** “A week has seven days. Its starting line is less universal.” An expandable note clarifies that the ISO-defined Monday-first week differs from some locale defaults; don't equate UI defaults with legal requirements.

**What must be verified later:** exact CLDR release; full territory enumeration; fallback behaviour; political/geometric territory coverage; permission/licensing; localisation of 'first day'. No answer region is presumed correct here.

### Sample round 02 — “The half-hour problem”

**Proposed question:** “At **12:00 UTC on a specified date**, which mapped territories contain at least one represented locality whose civil UTC offset ends in **:30 or :45**?”

**Interpretation:** Current offset for specified IANA locations at an exact instant; not a claim that all residents in each territory share that offset. The game must decide whether representative-zone coverage is sufficient; if not, this question should be withheld or the map unit changed.

**Player action:** Choose areas on a world map. A small mechanical time dial illustrates whole-hour, half-hour and quarter-hour tick marks *without displaying the answer*.

**The reveal:** Country/territory selections are overprinted with vivid rings from a clock-face pattern. A sourced note explains why calendar and time conventions can create non-hour boundaries.

**What must be verified later:** source tzdb release; selected instant and offset calculation; `zone1970.tab` / territory mapping limitations; subnational zones; disputed/remote locations; how a one-locality criterion affects fairness. No country list or numeric score is asserted here.

**Alternative if the half-hour question fails source/mapping QA:** replace it with another verified CLDR week-convention prompt rather than inventing coordinates.

## 8. In / Out / Later contract

| **IN: first pilot (subject to Stage 2–3 approvals)** | **OUT: pilot** | **LATER only after evidence and approval** |
|---|---|---|
| Mobile-first English browser game, accessible on desktop | Native mobile packages | Other languages including Georgian |
| One curated *Everyday Conventions* category | Accounts and synchronisation | Accounts/cloud sync if justified |
| Five shared daily rounds, 3–6 minute goal | Multiplayer, realtime duels | Cooperative or competitive modes |
| Country/territory-level claim experience as candidate | Freehand culture-heatmap guessing | Regional selections, probability/density maps |
| Intentionally skippable fictional tutorial | Random AI-generated questions | Curated language and environment categories |
| Visible correctness and source-backed mini-explanations | Monetisation/paywall, ads, trackers | Optional premium pack only if desired later |
| Short results and locally retained personal atlas record | Huge 365-day prebuilt question catalogue | Larger validated catalogue and seasons |
| Direction C identity with legible interaction | Generic map template | Expanded atlas illustration collections |
| No forced timers on the first UX hypothesis | Forced sign-up or friend invites | Optional timed/advanced modes |

**Scope boundary:** Stage 1 locks *product intent* only. Do not implement or assert exact scoring, timer, daily-rollover rules, renderer, framework, content dataset or colour values before their scheduled approval.

## 9. First-session intended experience (screen-level, not visual design)

| Step | What the player sees | What the player can do | What we need to learn |
|---|---|---|---|
| 1. Open (5–8 seconds goal) | One bold statement, today's plate count, Play | Start without account | Is premise understood? |
| 2. Practice (optional <30 sec) | Imaginary islands and 1 fictional pattern | Claim/unclaim, lock | Can they perform selection? |
| 3. Round 1 | Precise prompt, muted data map, claim count | Explore, claim, undo, lock | Can they distinguish pan from select? |
| 4. Reveal | Correct pattern, misses, excess claims, one fact | Inspect, open source note | Can they explain score outcome? |
| 5. Rounds 2–5 | New hidden rules, varied poster atmospheres | Repeat without tutorial | Is variety sufficient? |
| 6. Finish | Score summary and atlas plate | Share without spoilers or exit | Would they play again? |

## 10. Product risks and mitigations

| Risk / seriousness | Why it matters | Stage to resolve |
|---|---|---|
| **Critical: too little verified content** | Five Daily questions consume content quickly; obvious conventions may repeat | Stage 3 must supply five verified candidate rounds and a realistic 30-day feasibility estimate. If weak, change category/schedule with approval |
| **High: country-only model is inaccurate** | Subnational conventions, DST, territorial exceptions, microstates | Stage 2 select eligible units; Stage 3 validate each question's semantic fit |
| **High: zero-knowledge play feels random** | Arbitrarily tapping 200 countries is not fun | Stage 2 explore hints/limits/risk grammar; early playtests must test intuition rather than memory only |
| **High: niche tone confuses casual players** | “Conventions” may sound like a policy database | Precise, everyday examples, visuals, quick practice and strong editorial hooks |
| **High: output looks like a poster rather than a game** | Direction C can overwhelm controls | Stage 4–6 approve illustrative vs functional hierarchy separately |
| **Medium: geopolitical map choices** | Boundaries and ISO codes vary by data producer | Stage 3 explicit map policy and transparent missing-data handling |
| **Medium: daily game fatigue** | Same five-country-selection action repeats | Stage 2 meaningful risk, Stage 3 varied content, Stage 6 pacing test |
| **Medium: answer leaks** | Decorative art might reveal hidden distribution prematurely | Stage 4 art must be separate from undisclosed answer data |
| **Medium: timer and social pressure** | Restricts accessibility, makes fact discovery punishing | Start without forced timer; reconsider with evidence |

## 11. Success metrics — targets to test, not claimed results

Before public deployment, run **at least 8 moderated/observed usability sessions** across phones and desktops (ideally varied geography knowledge) and one separate factual source audit.

- **First-round comprehension:** ≥ 7/8 participants independently explain what they are selecting after the concise practice/example.
- **Selection competence:** ≥ 7/8 successfully claim, unclaim and lock without facilitator intervention.
- **Source clarity:** ≥ 6/8 can explain whether a reveal is a documented locale default, a legal rule, or a measured distribution.
- **Median daily session time:** target 3–6 minutes, excluding optional explanation reading; record actual distribution.
- **Perceived fairness:** ≥ 6/8 agree their wrong answer was understandable and appropriately explained.
- **Visual readability:** no severe readability/touch failure at 320, 360, 390, 430px widths; tested later.
- **Curiosity:** ≥ 6/8 voluntarily open at least one explanation or say they learned an unexpected fact. Treat this as qualitative signal rather than a statistical claim.
- **Content safety:** 100% of shipped rounds have explicit definition, date/version, geography unit, answer provenance and exception notes or justified N/A.

No retention or market validation is claimed from a prototype with no real users.

## 12. Stage 1 handoff / locked vs undecided

### Binding from Stage 0
- Product: **Invisible Borders**.
- Creative identity: **Direction C**, bold cartographic/typographic posters, original material-rich design.
- Approval gates after every stage.

### Stage 1 proposal requiring your explicit approval
- **Primary category:** Everyday Conventions (time, calendar and movement standards).
- **Audience:** curious 13+ general audience; phone-first; initial language English.
- **Format:** five rounds per day, ~3–6 minutes; no required account, paywall or timer; concise sourced reveal and atlas result.
- **Question grammar:** claim documented regions within an explicit date/version and geographical scope. Final interaction and scoring remain open until Stage 2.

### Not decided here (later approval)
- Tap vs area selection vs wager; scoring or score cap; country/territory definitions and disputed regions; actual published country answers; software stack; colour/type final assets; physical distribution method; launch and monetisation.

### One approval question

**Approve a five-round, mobile-first Daily with *Everyday Conventions* (clocks, calendars and movement rules) as the initial category, or request one specific product-scope revision?**

**Reply:** `APPROVE STAGE 1` / `REVISE: ...`

**STOP. Do not begin Stage 2 until Stage 1 is explicitly approved.**
