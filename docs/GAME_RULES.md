# Invisible Borders — Stage 2 Game Rules
## PROPOSAL FOR OWNER APPROVAL · Not production code · 2026-11-23

**Prior approvals:** Stage 0 (greenfield and 15-stage workflow), Stage 1 (English-first, 13+, five-round mobile Daily about *Everyday Conventions*: clocks, calendars and movement standards). **Direction C** remains binding. The mechanics and score below are proposed for Stage 2 approval; factual answer sets, country datasets, map renderer and visual subdirection are **not** approved or implemented.

## 1. Decision in one sentence

**Recommend `CLAIM & LOCK`: tap explicit, highlighted countries or territories on a world map; score by *baseline-adjusted F₀.₇*, which rewards both correctness and restraint and gives zero for the trivial “select all” strategy.**

The general Gazillion-like element is *calibrated commitment*: one more selection can capture a true border or damage precision. The game never asks players to remember a disconnected list of exact capitals.

## 2. Three paper prototypes, tested against the same category

All examples here are **fictional data** for interaction-design evaluation, not claims about the real world.

### A. Tap-to-claim countries — RECOMMENDED MVP

```
┌──────────────────────────────────────────────────┐
│ INVISIBLE BORDERS                02 / 05         │
│ Which marked places follow the hidden rule?     │
│                                                  │
│        WORLD MAP / 16 HIGHLIGHTED PLACES         │
│      [A]  [B]    [C]   [D]   [E]  [F]            │
│        [G]     [H]     [I]   [J]                 │
│             [K]     [L]  [M]  [N]  [O] [P]       │
│                                                  │
│ CLAIMED 5               UNDO    [LOCK THE MAP]   │
└──────────────────────────────────────────────────┘
```

The player taps a highlighted geographic unit to stamp it in their claim ink, taps again to remove it, and commits the entire selection. Exactly which units are in scope is visible. The player's **uncertainty is expressed by how many places they are willing to claim**; there is no extra confidence dial.

**Upsides:** precise yes/no data fit; low implementation and scoring ambiguity; reversible taps; clear keyboard/list fallback; easy explanation; map remains primary. **Costs:** can feel like a multiple-select quiz if not supported by an expressive world-map reveal; selecting a dozen individual areas is less spatially graceful than drawing one outline. **Mitigation:** 12–16 curated eligible units per question, tactile stamped selection, geographic context, strong full-map reveal and diverse spatial patterns. Never obscure exactly which units are eligible.

### B. Adjustable geographical area — REJECT FOR THIS CATEGORY

```
        ◯  ← move centre
      (◯◯◯) ← adjust radius
      on the map
```

One movable circle (optional rectangular mode), with independently adjusted radius; territories whose centroids are enclosed count as claimed. **Upsides:** intuitive precision-versus-coverage metaphor, expressive motion, low tap count. **Costs:** outcomes depend arbitrarily on a centroid, area projection, discontinuous locations and islands; even perfect knowledge of a scattered convention could be hard to express; circle can accidentally include irrelevant places. A country-centroid test is particularly misleading for large/disjoint territories. **Verdict:** not suitable for jurisdiction-level, potentially disconnected answers. **Future-only requirement:** a continuously measured source field, meaningful geographic scoring, an appropriate projection and circle-size controls.

### C. Tap-to-claim + confidence wager — REJECT FOR FIRST DAILY

```
  SELECT PLACES  →  CONFIDENCE: [CAUTIOUS] [SURE] [ALL-IN]
```

After claims, player chooses a wager. More confidence amplifies reward and mistakes. **Upsides:** explicit risk, emotional stakes, competitive variants. **Costs:** second decision slows rounds, may punish less confident novices, reduces clarity of why score fell, encourages arbitrary score-betting rather than geographic knowledge. **Verdict:** keep confidence implicit in selection for the first pilot. **Future-only requirement:** informed calibration tests, capped loss, an explainable multiplier and explicit owner approval.

### Comparison (5 = strongest fit; expert judgments, not usability-test data)

| Candidate | Novice clarity | Decision depth | Source-data fit | Mobile accuracy | Simpler to implement | Overall |
|---|---:|---:|---:|---:|---:|---:|
| A. Claim & Lock | **5** | 4 | **5** | **4** | **5** | **23/25** |
| B. Radius / area | 3 | **5** | **1** | 3 | 3 | 15/25 |
| C. Claim + wager | 3 | **5** | **5** | 3 | 3 | 19/25 |

The objective is **not** to choose the most novel-looking control in isolation: the control must encode the actual evidence correctly. Direction C provides the artistry; mechanics must stay truthful.

## 3. Exact MVP game contract (proposed)

### 3.1 Round unit and geography

1. A round shows a **geographically distributed editorial roster of 12–16 eligible countries/territories**, each clearly marked on the map, with visible labels or a corresponding accessible selectable list.
2. **Only marked eligible units are selectable and scored.** Noneligible places remain visible as contextual geography and cannot be accidentally claimed. The round heading explicitly says, e.g., **“16 PLACES IN PLAY”**.
3. A round has **3–9 positive targets** and **at least 3 negatives** in the eligible roster, and normally a positive prevalence around 25–60%; this is an editorial design target, not source-derived. The answer count is hidden before commit.
4. Source-specific editorial questions must state the actual unit: entire country, default locale convention, or at least one enumerated locality. If one polygon can't honestly carry the claim, **reject that question** or defer regional design rather than round a complicated border to a false national rule.
5. All answer units in the official Daily must have supported, binary classifications *for the defined date/version and roster*. Unknown/contested classification is **ineligible for that round**, not secretly treated as a negative.
6. A global map is shown for context, but the **round roster is finite**. The full evidence layer may be shown as an accurately sourced reveal only if Stage 3 can validate such a global layer. Otherwise the reveal precisely highlights the 12–16 eligible units and honestly labels the coverage.
7. For an island or tiny territory, an **inset and a selectable text-list control** provide equivalent access. Territorial identity and map treatment require explicit Stage 3 policy. No claim that a disputed border is politically legitimate is implied by the game.

**Why restrict the roster?** A full-world all-country multiple-select round could demand 50–100 tiny, exhausting taps and make the correct-answer count too dependent on world-country count conventions. An editorial roster enables a short, readable, fair session while still permitting geographic insight.

### 3.2 Round flow

```
DAILY START
   ↓
Optional fictional tutorial (first play; <30 seconds; skip allowed)
   ↓
ROUND 1 OF 5 — precise question + 12–16 marked places
   ↓
[Select mode] ↔ [Pan / Zoom mode]; tap-to-claim or unclaim
   ↓
Undo last claim/unclaim, reset all, optional definition/info
   ↓
LOCK THE MAP (if one or more claimed) — irrevocable
   ├─ OR SKIP ROUND (0 points; reveals answer)
   ↓
Result: 3-colour pattern for TP / FP / FN + distinct patterns/labels
Score breakdown + short editorial explanation + source/date/caveat
   ↓
NEXT BORDER → Round 2 ... Round 5 → final 0–5000 atlas plate
```

### 3.3 Exact controls and interactions

- Click or tap a playable country to claim it. A second tap removes the claim. Each country has one selection state across all of its polygons and markers.
- Drag with a mouse or one finger to pan a zoomed map. A drag preserves the current claims. The zoom and reset buttons are always available.
- Small countries have location markers where needed. Tab navigates playable countries and controls. Enter or Space toggles a focused country.
- **Undo:** reverses the most recent toggle; after reset there is an undoable clear action. No redo in v1. **Reset** clears all claims but requires no confirmation before lock; selection history remains available for one undo.
- **Lock:** enabled only when ≥1 eligible unit is selected, with a secondary **SKIP** for empty/no-confidence rounds. A simple “X places claimed” indicator is visible before lock; do **not** show the hidden truth, target count or predicted points.
- **Timer:** **none** in first version; no auto-submission, pace-pressure or forced animation. Optional timed variants only with separate approval later.
- **Skip:** zero points, still reveals researched answer/explanation. Does not retroactively use quiz data for guessing.
- **After lock:** no change to selections, no replay for the shared Daily, no leaking future answers. Results stay inspectable; optional WHY?/SOURCE links expand.
- **Navigation:** can return to completed round's result, never change an answer. If tab is accidentally closed mid-round, later implementation should save local draft selection where permitted; no Stage 2 storage implementation.
- **Completion:** 5 rounds, score sum 0–5000; show five result stamps and a spoiler-free share summary, no leaderboard or account dependency.
- **Daily date:** day boundary and timezone determination **not specified here**; Stage 11 will need an explicit decision, with no system-clock assumptions in rule tests.

### 3.4 Source and player confidence are different things

- **Player confidence** is communicated *behaviourally* through the number and pattern of claimed eligible places; it is not a 0–100% belief score and it is not measured psychological confidence. A player selecting five countries hasn't asserted an 80% probability.
- **Evidence confidence** is the *dataset's support* for classifying each unit. Stage 3 must record source title, version/date, locale/jurisdiction semantics, exceptions, and the uncertainty status. An unsupported classification must not silently become an answer.
- The reveal should say **“Source-recorded default, [version]”** or **“Rule in force on [date]”**, not “Everyone in this place always does X.”

## 4. Result-state grammar

| State | Meaning | Non-colour representation |
|---|---|---|
| Correctly claimed (TP) | Selected and in researched answer set | Solid hatch + ✓ / “HIT” |
| Wrongly claimed (FP) | Selected and not in answer set | Diagonal crosshatch + × / “EXTRA” |
| Missed (FN) | Not selected but in researched answer set | Dotted halo + ○ / “MISSED” |
| Correctly ignored (TN) | Not selected and not in answer | Muted base; no flash |
| Ineligible | Not part of the named roster | Faint/unselectable, with explanatory info |
| Uncertain / source not comparable | Cannot be scored | Must be excluded before publication; never coerced into a binary TN |

Reveal ordering: factual answer geometry → overlap/misses, score → explanatory insight → provenance. Strong illustrated poster-fracture transitions belong to later approved art stages; never allow a textured overlay to distort a polygon or hide a tiny state.

## 5. Proposed scoring choice: baseline-adjusted F₀.₇

Full derivation, eight-plus actual numeric cases and stress tests live in **`docs/SCORING_EXAMPLES.md`**. Key contract:

- Each eligible geographic unit weighs **one**. No weighting by political size, land area, population, wealth or claimed usage. This is a classification game of the *stated roster*, not geographic-area coverage.
- A round has `N` eligible units and `K` actual positives with `0 < K < N`.
- Define TP, FP and FN. Compute `F₀.₇` with **β² = 0.49**.
- Compute the same F-score that the blind **select-everything** strategy would receive, `F_all`.
- `roundScore = roundHalfUp(1000 × max(0, (F₀.₇ − F_all) / (1 − F_all)))`, clamp to `[0,1000]`.
- An empty guess or Skip gives **0**. Perfect set gives **1000**. Select-all gives **0**. Correct additional claims never reduce score; incorrect additional claims never improve it. Natural partial score covers near misses **within** the roster; no unexplained geographic-distance consolation points.
- `K=0` or `K=N` is **not eligible for this MVP**; never use a hard-to-interpret denominator convention to invent scores. Missing/corrupt source data invalidates a round *before* publishing it.

**Player-friendly score copy:** “You found X of Y true places and added Z extras. Tight selections score best; selecting everything earns nothing.” Show this alongside the actual score. The technical normalization is available behind “How scoring works.”

## 6. Tutorial: fiction, never an unsourced cultural claim

**Practice card title:** “THE VIOLET LIGHTHOUSE.” On a clearly labelled **imaginary** group of 8 islands, players are told that *A, C and F* have violet lights **only after locking**.

1. “Three colours of ink? No. One simple question: which islands have the violet lighthouse?”
2. Tap **A** and **C**, then try tapping **D** to claim it. Tap **D** again to unclaim. Observe the live “2 claimed” count.
3. Tap **Lock**; result reveals A, C, F. “You found 2. You missed F. No extra islands.”
4. Optionally tap “TRY ONE MORE” to test how adding the wrong island changes score; tutorial can repeat with identical fiction. Skippable; practice never affects Daily score.

Tutorial reveal values are fictional and will not be used as a real-world dataset. Need verify comprehension with target users in Stage 6.

## 7. Edge-case rules

1. **Tap empty/unclickable land**: no claim and optional soft message “Only marked places count.”
2. **Tap a small/distant island**: toggles its parent unit if eligibility maps to the parent; otherwise use named inset/list. Never create duplicate claims for multipolygon territories.
3. **Selected every eligible unit**: allowed and locked; score 0 by design; explanation explicitly says the game rewards selective knowledge rather than exhaustive selection.
4. **Selected none**: LOCK disabled; SKIP available; score 0. A hidden target set may never be empty.
5. **Exact answer**: 1000, no precision penalty or arbitrary bonus.
6. **One wrong country**: score diminishes; no extra unpredictable punishment.
7. **One omitted correct country**: score diminishes; correction visible on map and in text.
8. **Target countries geographically dispersed**: each independent eligible identity counts once; there is no area or connected-shape requirement.
9. **Large vs microterritory**: both weight 1 if and only if both are legitimate eligible units of the same declared type; map list/insets provide equal reachability.
10. **Solemn/controversial subject**: neutral source-led framing; no cartographic gimmick that caricatures living groups.
11. **Ambiguous administrative rule or source edition mismatch**: round is not published; mark unavailable rather than silently score against invented answers.
12. **Internet offline/unavailable**: no network assumption at Stage 2; candidate future local bundle design, but not implemented or committed.
13. **Low vision/colour differentiation**: patterns and HIT/EXTRA/MISSED labels accompany fills. Map interactions have list equivalents.
14. **Undo after commit**: unavailable. Back navigation reads the result only.

## 8. Risk notes & trade-offs

- **Core novelty risk:** a curated country roster can become a familiar “select all correct countries” quiz. Corrective design work in Stages 4–6 must make the map and reveal spatial, authored and surprising; do not imply the input alone is patentably novel.
- **Scoring density risk:** any score relative to a baseline can give low scores for cautious guesses when the target set is common; we therefore plan a curated roster with multiple real positives and negatives, and preflight score distributions in Stage 3, not arbitrary bonus points.
- **Data geometry risk:** rounded national boundaries are not reliable evidence for local practices or complex zone boundaries; do not ship questions that violate the unit meaning.
- **Content exhaustion risk:** five questions per day about conventions need robust research; if sufficient verified content cannot be found in Stage 3, revisit category or daily count with owner approval, rather than manufacturing content.
- **No live prototype claim:** the next file contains an entirely synthetic playable interaction mockup, not an implemented app or real map.

## 9. Current boundary and approval gate

**Complete at Stage 2:** the mechanical decision, control states, comparison of three prototypes, score proposal and fictional tutorial specification. **NOT complete:** real country data, licences, UX testing with participants, final UI, performance, map engine or daily persistence. Those belong to later stages.

**Question:** Approve **Claim & Lock** on a **12–16-place world-map roster** with **baseline-adjusted F₀.₇** scoring for the first playable version, or request a targeted revision?

**Reply:** `APPROVE STAGE 2` or `REVISE: [change]`.

**STOP — do not begin Stage 3.**

## Worldwide naming Daily — November 2026 playtest

The Daily entry opens five typed naming rounds. Press Start to reveal the rule and start three seconds of preparation, followed by thirty seconds of answering. Submit one country at a time. Each distinct matching country earns one point per round. Repeats and nonmatches earn zero. At the deadline the round closes automatically. Daily progress and its original deadline are stored on the device. The Personal Atlas reports the total number named across all five rounds. Individual levels are immediately available as unsaved practice. “Play the map edition” opens the earlier Claim & Lock game.

The naming bank evaluates all 197 supported countries for each of the 50 rules. Its scope covers the 193 UN member states, Palestine, Vatican City, Kosovo and Taiwan. Reproduce it with `python tools/build_world_naming.py --check`. The statistics edition uses 50 dated World Development Indicators series. Apply each threshold to the unrounded source value. Missing values are excluded, and reveals link to the series and list the qualifying values. Country names and aliases use the archived Countries snapshot.

In the timed Daily, typing a name and tapping its country on the neutral map submit to the same scoring rule and deadline. All 197 naming countries have a Natural Earth map target. Small countries have location dots and the map supports zoom and drag.

The coral bar measures the player's cumulative correct guesses across that date’s five rounds. Its fixed scale spans the available points for the date. The yellow marker shows the arithmetic mean of current daily totals for browsers that started that edition on this preview server, including zero scores. Each browser profile contributes one total per date. Practice can display the benchmark and contributes no scores to it. The local Vite development and preview servers store scores in `.local/daily-average.sqlite`; separate installations maintain separate averages. Reloading or retrying a submission preserves one contribution per browser and date.

## Guess the person

Open People to play a separate word-clue game. Each person belongs to one category and has eight clues in a fixed order. Three are visible at the start. Next clue reveals another without recording a guess. The circled information button explains a clue on hover, focus or tap. Each new incorrect roster guess opens one more clue. Repeated and unrecognized names leave the clue count alone. Give up reveals the answer at any point. After the eighth clue, the player can still guess.

Each guess shows the guessed person’s continent of birth and birth year. Feedback compares the answer’s continent and era against the guess. A difference of up to and including 100 years is the same era. For a larger difference, earlier or later describes the answer relative to the guess. The shuffled deck contains over 1,000 people. Each draw chooses a random remaining category and then a random remaining person in it. The card shows the category. Typing opens a filtered name picker; focusing an empty field keeps it closed. Hot, Warm, Cold and Era stamps explain each guess. Progress is stored in the browser.
