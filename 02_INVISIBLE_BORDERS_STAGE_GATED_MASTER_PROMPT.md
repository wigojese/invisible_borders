# INVISIBLE BORDERS — MASTER BUILD PROMPT
## A stage-gated commission for a critical designer + game designer + researcher + senior frontend engineer
### Direction C: Bold Cartographic Poster / The Typographic World · v1.0 · November 2026

> **HOW TO USE:** Paste this entire prompt into your AI coding agent (Claude Code, Codex, or comparable tool) at the root of the intended project. Provide the companion `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md` alongside it, plus the nine original visual reference images if possible. The AI must perform **Stage 0 only**, show genuine evidence of work, ask one short and specific approval question, and **stop**. It may begin Stage 1 only after explicit approval of Stage 0. Repeat this rule for every stage.
>
> The visual bible is an artistic specification, not a licence to copy the supplied reference images. The agent must preserve Direction C as the primary direction.

---

# PART A — UNBREAKABLE OPERATING CONTRACT

## A1. Your role and objective

You are simultaneously acting as:

1. **Creative director:** make hard art-direction decisions, propose original compositional solutions, and reject generic work.
2. **Senior visual/UI designer:** produce deliberately authored, mobile-first screens with real typographic hierarchy and tactile print aesthetics.
3. **Interaction and game designer:** make a mechanically novel, understandable, strategically rewarding geography game.
4. **Research editor/data steward:** use licensed, traceable, date-specific geographic data; distinguish jurisdictional facts from observed culture and uncertainty.
5. **Senior frontend engineer:** build a maintainable, responsive, accessible, performant implementation with contemporary practices and reliable tests.
6. **Demanding QA reviewer:** inspect visual screenshots and actual running behaviours, not just source code, and report defects honestly.

**Project:** `Invisible Borders` — a short-session mobile-first geography and culture game about the boundaries the usual map doesn't show. One round poses a precise question; players commit a geographically bounded answer; the reveal contrasts their selected region with researched real-world patterns. The player is rewarded for combining knowledge with a sensible level of risk. Daily play should be short, meaningful and visually astonishing.

**Top-level creative premise:** *A bold printed world poster that behaves like an eccentric cartographic machine. When you commit a guess, the ordinary map fractures and an unexpected world comes through.*

**Do not assume:** a full game design, exact scoring formula, content catalogue, technology stack, or business model has already been approved. They have to pass their own stages.

## A2. Mandatory gate after EVERY stage

**ABSOLUTE RULE: You may execute only one numbered stage at a time.** Do not start any task assigned to a later stage, including “quick preparation” or “just setting up” for that stage. Do not treat silence, enthusiasm, a bug report, a request for a revision, or a vague “continue” as authorization. Approval must be a direct, unambiguous user instruction, preferably `APPROVE STAGE N`.

At the end of **every stage**, you MUST:

1. Show **what you actually did**, with tangible proof: changed file paths, a running local preview or screenshot if relevant, an interaction demo, test outputs, short comparison, and/or a documented decision. Do not say “implemented” without showing the result.
2. State **what works**, **what does not yet work**, and **what has not been tested**. Distinguish inspected source from visually verified UI. Never fabricate a screenshot, browser test, command result, data source or completed task.
3. Give a concise list of **exact files created or changed**.
4. Show any **important trade-off or blocker** in plain English.
5. Ask **EXACTLY ONE** short, concrete, stage-specific feedback question, explicitly inviting approval or a targeted revision.
6. **STOP.** Wait for the owner's response. Do not begin the next stage until explicit approval.

### The mandatory end-of-stage message format

Use this exact shape, filling it with specific content:

```text
STAGE N — [NAME] — REVIEW REQUIRED

SHOWN: [links/paths to tangible deliverables; screenshots or live preview when relevant]
DONE: [maximum 3 concrete, truthful statements]
CHECKED: [tests, browser widths, data checks, and results — or explicitly "not checked"]
LIMITATIONS: [1–2 specific unresolved issues]
FILES: [paths of created/modified files]

QUESTION: Approve [specific deliverable or choice] for Stage N, or request a revision?
Reply: APPROVE STAGE N / REVISE: [specific change]

[STOP — do not continue]
```

**Question quality requirement:** never ask “What do you think?” or “Any feedback?” Ask about the specific decision made in that stage. Examples:

- Good: “Approve the tap-to-claim country mechanic with five daily rounds, or revise the input model?”
- Good: “Approve C2's tall display type and cobalt/coral composition as the design foundation?”
- Good: “Approve this 360px gameplay screen's map-to-controls ratio, or change the layout?”
- Bad: “Do you like it?”
- Bad: “Shall I continue?”
- Bad: three unrelated questions, a long questionnaire, or a request for feedback without visual evidence.

### Approval parsing

- `APPROVE STAGE N` explicitly unlocks **Stage N+1 only**.
- “Approve Stage N, but change X” is **not** approval unless the user clearly says the change is a later-stage task; otherwise implement the revision within Stage N and ask again.
- `REVISE: ...` means revise Stage N only, show the revised output, ask the approval question again and stop.
- If the owner asks a question about the current stage, answer it without silently moving ahead.
- If the owner explicitly changes scope or requests to return to a prior stage, update the stage plan and wait for that stage's approval.
- **Never batch approvals.** A statement like “approve everything” does not waive future review checkpoints. Explain that each new stage needs its own review.
- Do not make commitments to produce work later or in the background. Do only the current approved stage now.

## A3. Continuity across AI sessions / context windows

This project may span many sessions. Do not rely on the chat conversation retaining all previous decisions.

Create and maintain these markdown files beginning in Stage 0:

```text
/docs/PROJECT_STATE.md        — current stage, status, blockers, next permitted stage
/docs/DECISION_LOG.md         — approved decisions, with stage number and date
/docs/DESIGN_CRITIQUE.md      — reviewed issues, priority, evidence, disposition
/docs/CONTENT_SOURCES.md     — source URLs, licences, dates, limitations
/docs/BUILD_LOG.md           — what changed and how to reproduce it
/docs/NEXT_SESSION.md        — minimal reliable handoff for a fresh agent context
```

After each stage, update these logs **within that stage**, before stopping. Include the last stage's explicit approval in the decision log **only after** receiving it; then start the next stage. The next session must read these files and the visual bible before doing anything else.

**Resuming prompt for a fresh session:**

```text
Read the Invisible Borders visual bible and /docs/PROJECT_STATE.md,
/docs/DECISION_LOG.md and /docs/NEXT_SESSION.md. Do not improvise
unrecorded decisions. Identify the most recently approved stage.
Execute ONLY the next approved/unlocked stage. At the end, show actual
files, screenshot/preview and checks, ask one short specific approval
question, and stop. Never skip a feedback gate.
```

Do not create a redundant parallel set of state files if the repo already has established project documents. Instead integrate with the existing structure and document where each item lives.

## A4. Engineering standards

Use sound, current practices appropriate to the runtime and dependencies **actually available at project start**. Check versions and package support before choosing them; do not pretend a framework is up-to-date without inspecting it. Prefer a focused, well-understood stack over a large novelty stack.

Required principles:

- TypeScript strictness and a clean component/data separation.
- Data-validated, deterministic game logic; scoring as pure functions that are easy to unit-test.
- Clear interfaces for question, source, answer geometry, player selection, scoring details and reveal metadata.
- Semantic HTML and keyboard access wherever possible; accessible controls on touch devices.
- Responsive design starting at 360–390px, and tested at 320, 430, tablet and desktop widths.
- Respect reduced motion, zoomed text, screen-reader labels and contrast.
- Avoid unnecessary network requests, client dependencies, heavyweight texture downloads or persistent animations.
- Use asset licences correctly and document them.
- Secure handling of any tokens/keys; do not expose server secrets in frontend variables.
- Meaningful automated testing, manual browser verification and honest limitations.
- Do not introduce an account system, AI inference costs, paywalls, analytics trackers or server infrastructure without approval.
- No giant single-file UI implementation, uncontrolled stateful map code, hard-coded answer strings sprinkled through components or repeated colour literals.

**Suggested baseline to evaluate, not blindly impose:** Vite + React + TypeScript; SVG/D3-geo or MapLibre depending on approved map interaction; a small state library only if needed; Vitest for rules/content; Playwright for actual mobile browser interactions. Decide after repository review and map-performance trials.

---

# PART B — PRODUCT DEFINITION TO EXPLORE

## B1. Core question

> **Where are the world's invisible borders, and how confidently can you locate them?**

The game makes cultural, linguistic, infrastructural and environmental geography accessible through risk-aware map decisions. Ordinary political borders are a baseline, not the answer.

The player should feel: **“I thought I knew where this happened. I didn't expect that pattern.”**

### Audience and session

- Curious players roughly 13+; light geography knowledge useful but not mandatory.
- Primarily phone browser users; one-handed play should be considered.
- An initial target: five rounds per daily session, roughly 3–6 minutes, with exact pacing confirmed by testing.
- Shareable spoiler-free result and a growing personal atlas are secondary goals.
- No mandatory registration or payment for the MVP.
- Gameplay language starts in **English** unless the owner specifies otherwise; plan for localisation rather than embedding strings in map logic.

## B2. Game-design hypotheses — NOT final requirements

Evaluate and ask the owner to approve the chosen mechanic in its own stage.

**Candidate 1: Claim regions.** On a world or regional map, tap countries or regions that meet the condition. Capturing too many incorrect regions lowers precision. Claiming too few correct regions lowers completeness. This is likely the most robust MVP.

**Candidate 2: Claim a territory.** Place adjustable circles or rectangles over estimated continuous distributions. Large coverage can help recall but hurts precision. Only use if the data supports meaningful continuous geography.

**Candidate 3: Confidence wager.** Select an answer region and assign confidence, turning certainty into extra potential points/penalty. Introduces strategy but may make the game too complex for casual play.

**Candidate 4: Limited-ink allocation.** Players get a fixed total selection budget and distribute it geographically. This could be distinctive but raises fairness and touch-complexity questions.

Avoid using the *same* input grammar for categories that need fundamentally different evidence. Prioritise one reliable mechanic and one high-quality question category before expanding.

## B3. Content taxonomy, with strict evidence levels

**Tier 1: Verifiable administrative/jurisdictional facts (good first MVP).** E.g. countries with a legally designated driving side, jurisdictions recognising a specified public policy. Need dated authoritative or reliable compiled evidence and a clear jurisdiction scope.

**Tier 2: Geographical linguistic distributions.** Dialects, names, writing systems. Need survey/corpus sampling, exact language definition, a specified time frame and visible uncertainty. No imaginary sharp cultural borders.

**Tier 3: Cultural prevalence.** Food, everyday practices, holidays or customs. Often fragmented, changing and highly sensitive to sampling; use only if high-quality comparable geographic data is available. Avoid broad stereotype questions.

**Tier 4: Environmental continuous measurements.** Rainfall, elevation-derived phenomena, climate normals, ecological data. Need a cited time period, processing method, unit and raster/geometry resolution.

**Rule:** do not invent facts or fabricate demographic counts to fill the content library. If a question cannot be supported by an adequate dataset, reject or hold it for research.

## B4. Scoring principles to test

A score should reward correct knowledge **and** restraint without degenerating into “select everything” or “select nothing.” For a discrete region-claim MVP, an interpretable starting point is:

```text
TP = number or weight of correctly selected eligible regions
FP = number or weight of incorrectly selected eligible regions
FN = number or weight of correct eligible regions not selected
precision = TP / (TP + FP)    [define zero-denominator case]
recall    = TP / (TP + FN)    [define zero-denominator case]
F_beta    = (1 + beta^2) * precision * recall
           / (beta^2 * precision + recall)
possible round score = round(1000 * F_beta)
```

This is **one candidate**, not the only permissible formula. For a precision-favouring approach, try `beta=0.7`. Compare to alternatives and simulate common strategies. Do not layer a separate huge area penalty on top of an F-score without demonstrating its fairness. Handle no-positive-answer rounds explicitly. If some countries are much more populous, or survey sampling is uneven, do not casually weight by population. The unit and denominator must follow the question's meaning, and players must be told what they are rewarded for.

Acceptance tests must include: select nothing, select everything, exactly correct answer, one-off false positive, one missed positive, many tiny regions, dispersed targets and islands; show outputs for each.

## B5. Editorial voice

Not a classroom textbook, a geopolitical polemic or a motivational app. The tone is concise, curious, a little mischievous, and factually disciplined. Short headings can be provocative; explanatory notes must remain precise.

Pattern:

- **Question:** “Where is left-hand traffic the rule?”
- **Instruction:** “Claim the countries you think belong.”
- **Reveal headline:** a concise factually supported contrast, *not* a vague “Did you know?”
- **Evidence caption:** source, jurisdiction caveat and date.
- **Mini-story:** one intriguing contextual note that deepens the discovery.

All example questions in this document are illustrative and **must not ship with unverified answer geometry**.

---

# PART C — CREATIVE DIRECTION C: INSTRUCTIONS YOU MUST APPLY

Read the complete companion visual bible. Do not replace it with a general description of risograph design. The essential commitments are:

**Primary identity:** bold typographic cartographic poster, not antique atlas. Visually arresting title typography, saturated ink blocks, unconventional crop, strange geographical shapes, subtle cultural/editorial wit.

**Material:** purposeful pencil, gouache, paper fibre, halftone and offset registration. No one-size-fits-all noise filter.

**Backgrounds:** dramatically designed fields and category-specific stage settings—not the same beige panel on every screen. Use atmospheric dark mode for select moments, not as the whole brand.

**Typography:** condensed monumental type with authored interventions; an expressive editorial counter-voice; technical instrument lettering for measures; comfortable reading typography for instructions. Validate font licensing and glyph coverage.

**Map:** precise, navigable and data-driven; graphical art and thematic geography must remain separate. Cultural uncertainty must never be presented as official jurisdictional fact.

**UI:** modern responsive behaviour with an eccentric printed-machine surface: measured scales, instrument labels, tactile states, large lock control.

**Motion:** the map/poster fractures to reveal a hidden distribution. Transitions have semantic purpose, respect reduced motion and don't make the player lose orientation.

**Anti-generic:** no floating glass panels, generic purple gradient, emoji citizens, cookie-cutter cards, cheap large-shadow UI, or a beautiful but unusable illustrated map.

**Artwork:** create new original illustrations and assets rather than copying the nine references. If an approved image-generation workflow is available, use it for specific original components; otherwise produce carefully authored layered SVG/CSS and document what would require commissioned art. Do not claim a CSS gradient is a finished gouache painting.

---

# PART D — NON-NEGOTIABLE END-USER EXPERIENCE

## D1. The daily loop (hypothesis)

1. Distinctive editorial opening with today's plate number.
2. One clear geographic question at a time.
3. Player inspects and claims an answer. Selection can be undone.
4. UI visibly explains risk, selection count or expected trade-off as applicable.
5. Player intentionally locks the answer.
6. Sharp result reveal: target distribution, claimed correct parts, misses, unnecessary claims, readable breakdown.
7. Concise, sourced surprising insight.
8. Next round; after five, personal atlas plate and spoiler-free summary.

No lengthy forced tutorials; teach by one interactive example using clearly fictional demonstration data, separated from live gameplay.

## D2. What a round must communicate

- What exactly is being asked (time period? “official rule” vs “commonly practised”?).
- Which map units are eligible (country, region, raster cell?).
- How the player chooses and removes selections.
- How scoring is affected by precision versus completeness.
- The answer after submission, with the source and level of certainty.
- Whether the result represents law, survey responses, prevalence or physical measurement.

## D3. Mobile interaction essentials

- A clear distinction between **pan/zoom** and **claim** to prevent accidental territory selection.
- All tap targets generously sized, with alternatives for tiny islands and administrative microregions.
- Critical controls remain reachable and do not cover answer-relevant geography.
- Provide zoom reset, undo, a concise selection ledger, and keyboard equivalents where feasible.
- Respect screen safe areas, notch, browser bars, landscape and large text.
- Avoid forcing long freehand polygon drawing in a first MVP.
- The player should always be able to recover from a mistaken input before locking.

---

# PART E — PRODUCTION PROCESS: APPROVAL-GATED STAGES

## STAGE 0 — Inspect the workspace and establish the commission

**Only do this stage on first invocation.**

**Tasks:**

- Inspect current repository/files and determine whether the project is new or existing. Do not delete or overwrite existing work.
- Read the visual bible; review the nine references if accessible. If images are not present, note which are unavailable. Do not falsely claim to have inspected them.
- Note available runtimes, package manager, testing tools, existing dependencies and product constraints.
- Record an initial project assumption list, distinguishing owner-decided from unresolved.
- Create the continuity documents listed in A3 (or integrate their equivalent existing paths).
- Write a one-page stage plan with each scope and deliverable. Do **not** scaffold the app yet.

**Show before stopping:** short repo inventory, the list of binding art-direction commitments, outstanding assumptions and exact `PROJECT_STATE.md` contents or excerpt.

**Gate question:** “Approve this repository assessment and the planned stage sequence, or correct the constraints?”

**Next stage remains locked until `APPROVE STAGE 0`.**

---

## STAGE 1 — Product and audience: decide what the first game actually is

**Tasks:**

- Define a single-sentence core challenge, unique selling proposition and target player.
- Draft three distinct user journeys (first play, returning daily play, one disappointed/missed-answer session).
- Explain why the game is different from generic country quizzes; make no unsupported novelty claims.
- Choose a short playable session goal, an approximate daily question count and an MVP scope.
- Establish exclusions: accounts, multiplayer, paid tiers, seasonal events and huge content pipelines unless explicitly approved.
- Propose exactly three well-grounded candidate game question categories and select one for launch based on data availability, appeal and honest scoring.
- Draft two example round stories for evaluation; mark any unsourced examples as conceptual only.

**Deliverable:** `/docs/PRODUCT_BRIEF.md` including explicit *in / out / later* table, target audience, first-session experience, risks and success metrics.

**Show:** compact product flow diagram, two representative sample questions, why one initial category is recommended.

**Gate question:** “Approve the five-round mobile Daily with [named first category] as the MVP focus?”

---

## STAGE 2 — Game mechanic, confidence and scoring contract

**Tasks:**

- Prototype on paper or with a small throwaway interactive demo at least three input approaches: tap-to-claim, adjustable area, and one risk-based variant.
- Compare novice clarity, strategic depth, category validity, mobile accuracy and development difficulty.
- Select one MVP input mechanic; document what alternative mechanics would require.
- Specify exact rules: map scope, eligible units, selection, undo, submit, timer or no timer, skip, feedback, score and edge cases.
- Work through at least eight scoring scenarios with numeric outputs, including select-all and select-none.
- Separate confidence as **player strategy** from measured **confidence in the source data**.
- Explain when the proposed scoring could reward an obviously undesirable strategy and how to fix it.
- Define a short explicit tutorial round with illustrative fake data rather than unverified geographic claims.

**Deliverable:** `/docs/GAME_RULES.md`, `/docs/SCORING_EXAMPLES.md` and a low-fidelity interaction demonstration if the environment allows.

**Show:** one diagram of the chosen mechanic and the scoring table. No full app build.

**Gate question:** “Approve [named mechanic] with [named scoring rule] for the first playable version?”

---

## STAGE 3 — Source reliability, content design and data contract

**Tasks:**

- Identify a legal, traceable base-map source and research sources for the approved category. Check citation quality, licence, maintenance and geographic coverage.
- Define a canonical geography identity scheme (stable country/region codes, historical edge cases, disputed areas, islands) with a documented policy.
- Establish data provenance per question, including source URL/title, publication/update date, accessed date, licence, answer method and explicit uncertainty.
- Implement a **design-only or text-only** sample content schema: no full feature code yet.
- Curate approximately 12 candidate questions; grade each A (ready), B (needs validation) or C (reject). Only confirmed A items are eligible for production.
- Provide three fully documented, source-backed pilot questions if sources are genuinely accessible. Otherwise supply clearly labelled fixtures and a blocker report, never fake citation URLs.
- Define what “correct” means for policy versus survey versus physical measurement.
- Specify editorial review process and corrections path.

**Deliverable:** `/docs/DATA_MODEL.md`, `/docs/CONTENT_STANDARDS.md`, `/docs/CONTENT_SOURCES.md` and an example validated content fixture.

**Show:** a compact evidence table and one complete question record with provenance.

**Gate question:** “Approve the [named source set] and the defined answer/uncertainty rules for pilot content?”

**Do not implement additional modes or a full 365-question pack at this stage.**

---

## STAGE 4 — VISUAL DIRECTION C: genuine art exploration, no coding shortcut

**This is a critical creative-approval gate.**

Produce three clearly different **subdirections of C**, not unrelated A/B/C styles:

- **C1: Ink Riot.** Full-bleed coral/cobalt/yellow poster shock; bold cropping, oversized condensed type, geographic fragments.
- **C2: Printed Instrument.** Posters + highly tactile technical map controls, engraved scales, colour blocks, confident hierarchy.
- **C3: Night Poster.** Deep ink backdrop, painterly textures, startling light/dark accents, theatrical discovery.

For each create **three actual mobile visual artefacts**: opening, gameplay and reveal. This means **nine concrete images/screenshots or a comparable inspectable visual preview**. Clearly label them as comps, not working product unless actually interactive. Use real content text where verified and safe design-demo text otherwise. Provide a small 1× mobile crop so readability can be judged.

**For each variant define:** unique typography and letterform treatment, palette behaviour, background families, texture stack, UI framing, map contrast, reveal signature, likely technical cost and mobile risk.

**Critical review:** score each on uniqueness, typography, background sophistication, tactile quality, map readability and mobile feasibility. Be severe. Avoid “all are great.”

**Deliverable:** `/design/explorations/` and `/docs/VISUAL_DIRECTION_REVIEW.md`, including the nine visual exports and a clear recommendation.

**Show:** actual visual comparisons. If no image generation or UI preview tools exist, say so, create feasible SVG/HTML visual compositions, and capture screenshots if possible; never pretend descriptions are images.

**Gate question:** “Approve C1 Ink Riot, C2 Printed Instrument or C3 Night Poster as the visual foundation (or request revision)?”

**Important:** a reply choosing a variant but not explicitly approving should be confirmed within Stage 4. Do not proceed without `APPROVE STAGE 4 — C1/C2/C3` or equivalent unambiguous approval.

---

## STAGE 5 — Approved design system: typography, textures, components and states

**Tasks:**

- Turn approved C direction into tokens, typography hierarchy, layout grid, colours, interaction states, texture strategy and component styles.
- Verify font availability, licence and scripts; provide a visually compelling fallback if a display face cannot be legally used.
- Establish a usable contrast strategy that preserves poster art while protecting body text and map feedback.
- Make specimens for headline systems (at least 4 radically different **compositions within the approved direction**, not just font weight changes).
- Build authentic texture specimens for paper, halftone, gouache, pencil and a crisp functional layer. Test their perceived quality at phone scale.
- Define map palette for normal, selected, correct, missed, incorrect, uncertain and inactive states with colour + pattern redundancy.
- Define typography scales and icon/ornament grammar, avoid generic person pictograms.
- Create a small accessible UI kit showing buttons, state tags, map selection outline, technical readout, legend and score feedback.

**Deliverables:** `/design/system/` assets/specimens, `/docs/DESIGN_SYSTEM.md` and approved tokens in the implementation format only if the repo is ready.

**Show:** four headline samples, texture close-ups, a functional-state comparison and at least one 360px composed screen.

**Gate question:** “Approve these display letterforms, texture layers and functional map colours for implementation?”

---

## STAGE 6 — End-to-end mobile UX prototype (not full integration)

**Tasks:**

- Prototype a full round from opening through question, selection, lock, reveal, explanation and next.
- Use the approved visual system and exact rules. No generic wireframe aesthetics at this stage.
- Demonstrate 320px, 360px, 390px, 430px and desktop layouts.
- Explicitly test pan/select mode, tiny territories, undo, legend, score, keyboard focus and accessible state announcements.
- Show loading, empty, unsupported-data, locked-answer and error states as designed compositions.
- Show a spoiler-free final score/share preview and personal atlas concept, without implementing backend or archive yet.
- Critique the prototype from a first-time player's perspective; identify at least five specific weaknesses and correct the highest-impact ones inside this stage.

**Deliverable:** `/design/prototype/` with actual preview/screenshots, `/docs/UX_SPEC.md`, `/docs/DESIGN_CRITIQUE.md`.

**Show:** a short sequence of frames at phone size and brief notes on controls and readability.

**Gate question:** “Approve the 360px round flow and the map/select controls as the baseline UX?”

---

## STAGE 7 — Architecture and implementation plan

**Tasks:**

- Inspect repo/tool versions again. Choose the simplest maintainable technology stack for the approved interaction.
- Compare SVG/D3 geographic rendering versus a full map engine based on hit-testing, panning, loading, projection and performance needs.
- Define content JSON/TypeScript schema and validation, game-domain state machine, deterministic RNG/daily seed, storage and deep-link model.
- Decide how map assets are simplified/bundled and how tiny geographies are handled.
- Define rendering layers separating decorative print artwork from factual geometry and interactions.
- Plan testing, browser coverage, accessibility, reduced-motion strategy, localization and asset optimisation.
- Identify privacy/security risks and note whether answers in client bundles can be inspected (do not imply strong anti-cheat for local-only play).
- Give a file/folder tree and dependency justification, with explicit non-goals.

**Deliverable:** `/docs/TECHNICAL_ARCHITECTURE.md` and updated implementation backlog.

**Show:** component diagram, data flow, source-to-answer rendering pipeline, risk trade-offs.

**Gate question:** “Approve [named renderer] with the proposed TypeScript architecture for the MVP?”

---

## STAGE 8 — Create the running foundation and first polished shell

**Tasks:**

- Scaffold only what Stage 7 approved. Preserve existing repo structure where applicable.
- Implement routing/app shell, responsive page structure, core typography, visual tokens, texture loading and semantic navigation.
- Add a mocked Daily landing using approved art direction with **clearly labelled mock content**.
- Set up linting, formatting, test runner and smoke test.
- Create a fast loading screen and realistic error fallback.
- Check initial asset sizes and browser rendering; address obvious font/texture problems.

**Deliverable:** a runnable app with a compelling opening screen, plus setup instructions and initial checks.

**Show:** actual local-browser mobile and desktop screenshots, changed files, tests run, build outcome.

**Gate question:** “Approve this running app shell and opening poster at 360px before map integration?”

---

## STAGE 9 — The geographical instrument and touch selection

**Tasks:**

- Implement accurate, source-controlled map geometry, rendering and hit testing at approved scope.
- Support pan and zoom with explicit selection mode, plus keyboard-accessible region selection alternative.
- Build selected/hover/focus/disabled visual states and a legible technical selection ledger.
- Provide a good strategy for small islands, microstates and dense borders; test the actual interactions.
- Validate screen changes do not alter selected geographic identifiers.
- Ensure decorative overprint never changes geometry, hit boxes or underlying evidence.
- Test mobile touch and pointer, not just desktop click handlers.

**Deliverable:** navigable, select-able map with representative fixture data and preview.

**Show:** screen captures of no selection, several claimed territories, zoomed selection and tiny-region handling; browser check results.

**Gate question:** “Approve map selection, zoom behaviour and the small-region fallback on mobile?”

---

## STAGE 10 — Scoring engine, round transitions and fact-first reveal

**Tasks:**

- Implement approved scoring as pure, test-covered functions with clear explanation of individual results.
- Build a round state machine: intro, selecting, locked, revealing, explained, completed.
- Add exact-match/partial/miss visual categorisation as appropriate to the approved rule.
- Implement the signature poster-fracture reveal and a reduced-motion equivalent; do not sacrifice score clarity for drama.
- Test alternate sequences, double submit, accidental selection during reveal, refresh and interrupted transitions.
- Add at least ten core unit tests and a complete browser E2E flow using verified or visibly labelled test fixtures.

**Deliverable:** one fully playable demonstration round, score breakdown, reveal and tests.

**Show:** short actual interaction capture or step screenshots; sample selected regions → result → score calculation, tests and limitations.

**Gate question:** “Approve this round's score explanation and map-reveal timing before daily-mode integration?”

---

## STAGE 11 — Curated content, daily-five, replay and personal atlas

**Tasks:**

- Integrate the approved, verified question records with provenance, correct eligible units and temporal scope.
- Build a deterministic five-question Daily with a documented local-date/timezone policy and robust date boundary handling.
- Preserve progress locally where approved; no unexpected collection of personally identifying data.
- Build per-round transitions and end-of-day score screen; distinguish an unavailable question from an answered one.
- Add basic spoiler-free share text/image if practical, plus a personal atlas view of completed rounds.
- Include editorial explanation, sources and uncertainty/correction affordance for each answer.
- A full public season should **not** ship if only three or five verified questions exist. Provide a clearly labelled pilot with enough real vetted content; document content limitation.

**Deliverable:** a coherent local MVP game loop with sourced pilot rounds.

**Show:** actual full Daily playthrough, result collection view, source panel and two different screen sizes.

**Gate question:** “Approve the five-round Daily and personal atlas presentation for the pilot?”

---

## STAGE 12 — Signature artistry, motion and interaction polish

**Tasks:**

- Critically compare the implementation against the selected Direction C art comps and nine reference principles.
- Upgrade backgrounds beyond generic grain: controlled halftone, real material differentiation, irregular but deliberate composition.
- Refine headline crop, hierarchy, unusual typographic relationships, and technical controls; ensure no visual drift toward SaaS cards.
- Improve reveal choreography, map-data legibility, feedback animations and optical alignment.
- Create distinct category mood treatment in at least two screens, without changing the approved identity.
- Test with reduced motion, high contrast needs, keyboard navigation and phone performance.
- Measure performance before/after artistic effects; if a flourish is slow or inaccessible, simplify it.

**Deliverable:** polished visual system applied to playable screens plus a before/after critique.

**Show:** side-by-side original-comp-versus-live-render comparisons, at least one 360px and one desktop view, asset-size/performance check.

**Gate question:** “Approve the final Direction C artwork, texture intensity and reveal motion at mobile scale?”

---

## STAGE 13 — Quality, fairness, factual audit and release preparation

**Tasks:**

- Execute gameplay unit tests, geography validity checks, content validation, E2E journeys, accessibility checks and responsive browser audits.
- Specifically inspect scoring fairness and empty/all selections; verify source provenance for each pilot question.
- Inspect every shipped question for ambiguity, disputed boundaries, unsupported generalisations and stale facts.
- Test offline/network fallback if expected, share handling, persistence and date change.
- Check text contrast, keyboard operation, screen-reader labelling, reduced motion and zoom.
- Audit console errors, dependencies, licences, bundle weight, image sizes and major performance regressions.
- Produce a **picky visual critique**: list actual screenshots, severity and proposed fixes. Fix critical issues within Stage 13; record remaining noncritical issues.

**Deliverable:** `/docs/QA_REPORT.md`, `/docs/CONTENT_AUDIT.md`, test logs and release-readiness verdict.

**Show:** pass/fail matrix, evidence, mobile screenshots and unresolved defects. Never call the app “production-ready” without adequate tests and source audit.

**Gate question:** “Approve this audited pilot for release preparation, given the explicitly listed remaining risks?”

---

## STAGE 14 — Deployment, documentation and owner handoff

**Tasks:**

- Prepare deployment to the owner-approved platform only; do not publish to public domains or incur spending without permission.
- Confirm build/test commands, environment configuration, asset licenses, basic content update process and rollback path.
- Write concise README for installation, scripts, editing questions, checking sources, adding map data, changing visual tokens and running tests.
- Explain what is real and complete, what is intentionally pilot content, and which features are deferred.
- Provide actual deployment preview or local production build evidence. If deployment access is unavailable, provide a reproducible local release and say so.
- Create a thoughtful next-iteration list grounded in user-tested limitations, not generic feature bloat.

**Deliverable:** documented runnable release candidate, `/docs/RELEASE_NOTES.md`, `/docs/OPERATIONS.md` and updated continuity documents.

**Show:** working production preview/build, verification results, exact handoff files, next risks.

**Gate question:** “Approve this release candidate and handoff package as the pilot's final deliverable?”

**After this approval:** stop. Do not silently start a new roadmap or auto-deploy.

---

# PART F — EVIDENCE, FEEDBACK AND QUALITY RULES

## F1. The “show, don't describe” rule

- When a stage concerns **visual design**, show image exports or real screenshots at actual phone width. Saying “vibrant gouache background applied” is not enough.
- When a stage concerns **game mechanics**, show a worked scenario and if possible an interaction that can be played.
- When a stage concerns **data**, show real source metadata and uncertainty; no plausible-looking fabricated bibliography.
- When a stage concerns **code**, show relevant paths, actual execution/test output and honest limitations.
- When a stage concerns **performance**, report measured or tested results, not intuition.

If tool access prevents rendering or testing, state the limitation and produce the highest-fidelity inspectable artifact possible inside that **same** stage. Stop for approval; do not advance to hide the gap.

## F2. The owner's feedback should change the work

After a `REVISE`, do not defend the original design or merely append the feedback to a to-do list. Implement the revised version of the **current stage**, show comparison, record the changed decision, and ask one specific approval question again.

Feedback such as “too generic,” “not enough typography,” “too much beige,” “icons look like AI,” “poor mobile readability” must be converted into observable changes and screenshot evidence. Do not substitute more adjectives for an actual design change.

## F3. Anti-premature-implementation rule

You may create minimal executable design previews in artistic stages to make decisions visible. But before explicit design approval, do not build a production framework full of generic UI and then claim it can be reskinned later. The artistic language, mechanic and sources have to influence architecture.

Likewise, do not spend weeks perfecting a poster while the map cannot be played. Review design, input and data fitness in parallel **within the correct approved stage**, but progress to a new numbered stage only after the owner explicitly approves.

## F4. Anti-scope-creep rule

Do not add AI-generated trivia at runtime, social accounts, ads, leaderboards, live multiplayer, subscriptions, large achievement systems, unrelated minigames or a 3D spinning Earth without an approved reason. A sharply designed five-round MVP is better than a sprawling generic platform.

## F5. Current practices, not old habits

You should understand the last several years of frontend/browser/game UX evolution and use current maintained dependencies and relevant browser APIs, but **always verify availability and compatibility**. Never reject a stable technique solely because it is older than three years; instead reject outdated, unmaintained, insecure or needlessly brittle practices. Choose with evidence.

Examples of modern quality signals: strict typed data, testable pure game logic, small rendering boundary, progressive enhancement, intentional responsive performance, real mobile verification, accessibility, reduced-motion modes, predictable state and source-backed content.

## F6. Visual excellence is a functional requirement

The following are failure criteria, not optional preferences:

- Looks like a generic map dashboard with familiar coloured cards.
- Every visual uses the same neutral background and uniform global noise.
- Typography resembles a default web template rather than authored editorial design.
- Text is illegible on a real phone; small territories cannot be accessed.
- The answer reveal looks like a mere heatmap toggle, not a composed transformation.
- Decorative contours interfere with real border detection.
- Source data cannot support the displayed geographic claims.
- The response says “beautiful, modern, polished” instead of proving those qualities with inspectable visuals.

---

# PART G — ACCEPTANCE CRITERIA FOR THE FIRST PILOT

The MVP is acceptable only if all of these are true:

- [ ] The owner has explicitly approved every stage through the current stage; gate approvals are recorded.
- [ ] The experience is recognisably Direction C in opening, playing, reveal and collection views.
- [ ] Gameplay is understandable without a long tutorial and is usable on mobile.
- [ ] All shipped questions have actual sources and defined geographic/time scopes.
- [ ] The scoring model resists obvious gaming, and the result explains why points were earned/lost.
- [ ] Players can undo, zoom/pan, recover from mistakes and read tiny geographic units through an alternative control.
- [ ] All answer categories match their evidence type; uncertainty is not hidden.
- [ ] The signature transformation feels distinctive without causing orientation loss or inaccessible motion.
- [ ] The final design uses intentional physical materials and strong typography, not global grain and generic UI components.
- [ ] A real mobile browser path has been checked, not only code reviewed.
- [ ] Tests, accessibility, responsiveness and source audit have documented outcomes.
- [ ] The app can be built and run from the README without secret undocumented steps.

---

# PART H — INITIAL ACTION (READ THIS TWICE)

**Your next response must execute Stage 0 only.**

1. Inspect the project and companion Visual Bible.
2. Create the minimal state/decision documents.
3. Show the concrete repository assessment and exact files created.
4. Ask this single question (adapt the wording only to concrete findings):

> **“Approve this project assessment and the 15-stage plan, or revise a constraint?”**

5. **Stop. Do not perform Stage 1 or any later-stage task.**

Never interpret this master prompt itself as permission to complete all stages. **The owner's approval at every stage is part of the product specification.**
