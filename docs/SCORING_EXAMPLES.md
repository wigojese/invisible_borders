# Invisible Borders — Stage 2 Scoring Simulations
## Candidate: Baseline-adjusted F₀.₇ · **NOT YET APPROVED** · 2026-11-23

All samples refer to **fictional letter-labelled regions**, never actual countries. Values were produced by `tools/stage2_scoring_check.py`, which exhaustively evaluates all 65,536 subsets of a 16-region test problem. These are deterministic design checks, not observed player behaviour or a production codebase.

## 1. Why a specialized score is necessary

Goal: reward correctly discovering the pattern **and** resisting indiscriminate guessing. Two simple scoring models fail:

- **Precision alone (`TP/(TP+FP)`)** permits claiming only one known-positive region for a perfect score, while leaving most of the map undiscovered.
- **Raw F₀.₇** balances precision and recall but **rewards clicking every region**. In the illustrative `N=16, K=5` round, select-all gets ~404/1000, a surprisingly strong score for a completely uninformed strategy.

The proposed solution preserves F₀.₇ as the accuracy metric but subtracts the score achieved by claiming everything, then scales remaining quality into the 0–1000 range. “Selecting all” becomes **0 points**, while the truly exact set earns **1000**.

## 2. Mathematical specification

Let `U` = eligible set, `T ⊂ U` = researched correct units, `S ⊆ U` = player's locked claims; `N=|U|`, `K=|T|` with `0<K<N`. Every eligible geographic identity has weight 1.

```text
TP = |S ∩ T|
FP = |S \ T|
FN = |T \ S|
TN = N − TP − FP − FN

β = 0.7            β² = 0.49
P = TP / (TP+FP)   [if S empty, define P=0]
R = TP / K
F₀.₇ = (1 + 0.49) TP / ((1 + 0.49) TP + 0.49 FN + FP)
       [if TP=0, F₀.₇ = 0]

F_all = 1.49 K / (0.49 K + N)
# F_all is precisely the F₀.₇ score when S=U

skill = max(0, (F₀.₇ − F_all) / (1 − F_all))
score = clamp(roundHalfUp(1000 × skill), 0, 1000)
```

- All computations should use a stable representation and a documented positive-value half-up rounding rule; avoid cross-browser floating-point off-by-one discrepancies by testing reference fixtures in the eventual TypeScript engine.
- `TP=0` gives 0. `S=∅` gives 0. `S=U` gives 0. `S=T` gives 1000. `0<K<N` is a strict publication validation rule.
- Strict monotonicity holds for the *unrounded raw score* as targets are added and extra false claims removed, although clamping and rounding can produce equal integer outputs.
- Explain normalization as “points are for beating the blind select-everything strategy,” not as a mysterious area multiplier.

## 3. Numeric worked cases — same fictional problem

```
Eligible units:  A B C D E F G H I J K L M N O P   (N = 16)
True answer:     A     D     G   I       M         (K = 5)
Blind-all F₀.₇: 7.45 / 18.45 = 0.403794...
```

| Scenario | Claims | TP | FP | FN | F₀.₇ | Round points |
|---|---:|---:|---:|---:|---:|---:|
| None / abstain | 0 | 0 | 0 | 5 | 0.000 | **0** |
| All 16 units | 16 | 5 | 11 | 0 | 0.404 | **0** |
| Exactly A,D,G,I,M | 5 | 5 | 0 | 0 | 1.000 | **1000** |
| Perfect + wrong B | 6 | 5 | 1 | 0 | 0.882 | **802** |
| A,D,G,I (miss M) | 4 | 4 | 0 | 1 | 0.924 | **873** |
| A,D,G,I + wrong B | 5 | 4 | 1 | 1 | 0.800 | **665** |
| A,D,G, no extras | 3 | 3 | 0 | 2 | 0.820 | **698** |
| A,D + wrong B,E | 4 | 2 | 2 | 3 | 0.462 | **98** |
| A–H inclusive | 8 | 3 | 5 | 2 | 0.428 | **40** |
| Miss geographically isolated M | 4 | 4 | 0 | 1 | 0.924 | **873** |
| Select only isolated M | 1 | 1 | 0 | 4 | 0.432 | **47** |
| All except P | 15 | 5 | 10 | 0 | 0.427 | **39** |
| Only wrong B,C,H | 3 | 0 | 3 | 5 | 0.000 | **0** |

### Example arithmetic: one false positive

With A,D,G,I,M and wrong B selected: TP=5, FP=1, FN=0.

`F₀.₇ = 7.45 / (7.45 + 1) = 0.8816568…`

`skill = (0.8816568… − 0.4037940…) / (1 − 0.4037940…) = 0.8015…`

`score = 802` using half-up rounding.

### Why the isolated-island cases matter

*M* is explicitly a geographically distant fictional island. The scoring rule assesses **whether a geographic identity was correctly classified**, not polygon size or centroid distance. Missing M costs exactly as much as missing A. Accessibility and island selection are UX obligations, not mathematical size weights.

## 4. Contrast with other scoring candidates

| Scenario for N=16, K=5 | Precision-only ×1000 | Raw F₀.₇ ×1000 | Proposed adjusted F₀.₇ |
|---|---:|---:|---:|
| Claim one positive only | 1000 | 432 | **47** |
| Claim exact five positives | 1000 | 1000 | **1000** |
| Claim all 16 places | 313 | 404 | **0** |
| Claim five positives + one extra | 833 | 882 | **802** |

The adjusted method is **not** a formal probability calibration score. It creates a practical competition against a no-knowledge all-click baseline. This is a game-design value judgment; only user testing can tell us whether players perceive it as fair.

## 5. Potential exploit analysis

**Exploit: select all.** Fixed: exactly 0, unlike raw F₀.₇.

**Exploit: select nearly all.** Muted rather than eliminated: in this sample, “all except one known negative” earns only 39/1000. This is low compared with a knowledgeable selection. A near-all player can still beat a completely empty submission by 39; no absolute prohibition or artificial discontinuity is used.

**Exploit: select one surely correct country.** Precision alone gives 1000; baseline-adjusted F₀.₇ gives only 47/1000 here, so collecting more genuine positives matters. With high K, the same strategy may get 0 after baseline correction; this must be examined in player testing.

**Exploit: massive country set hidden behind map.** Avoided by defining a finite on-screen eligible roster; unmarked countries can neither improve nor reduce score.

**Exploit: unusual answer prevalence.** If positive targets are extremely common (e.g. K≈N), blind selection is hard to beat and partial answers may score unusually low. Don't fabricate a bonus. Instead, editorially **balance candidate rosters** (nominally 3–9 positives among 12–16, at least 3 negatives) and reject rounds where the question is uninteresting or the source can't distinguish units reliably.

**Exploit: guessing from the background art.** Later art/data stages must ensure illustrations don't encode true units before lock; similarly roster order and label emphasis must not systematically signal answers.

**Exploit: exhaustive trial and error.** Daily round is one irrevocable lock; practice mode is fictional and never feeds a live correct-answer roster. Local persistence and daily content integrity need later-stage treatment.

## 6. Invariants proven by exhaustive test

Script: `tools/stage2_scoring_check.py` (Python stdlib, Decimal arithmetic, half-up rounding). Test fixture N=16, K=5:

- Enumerated **all 2¹⁶ = 65,536** possible selected subsets.
- **Every score** in [0,1000].
- Correct set = 1000; select-all and select-none = 0.
- Adding a *correct* unselected target never **decreases** the score.
- Adding an *incorrect* unselected target never **increases** the score.
- No claim of observed player satisfaction, 320px usability or production TS parity.

To re-run from project root:

```bash
python3 tools/stage2_scoring_check.py
```

## 7. Staged decisions, not hidden assumptions

**Stage 2 owner approval request:** claim toggle / 12–16 eligible places / no timer / adjusted F₀.₇.

**Stage 3 research:** validate the proposed content category, geography identity, candidate roster integrity, source rights, publication date and disputed/unknown regions. **Do not** choose an unsupported answer set merely because it makes scoring interesting.

**Stage 6 and Stage 10:** verify score explanation with people, validate controls and later implement deterministic TypeScript functions/tests; adapt formula only by owner-approved revision if pilot feedback reveals fairness problems.

**Stage 11:** local Daily persistence, exact date rollover, share output and personal atlas records.

**Not approved or implemented:** real-world answer facts, country polygon rendering, map library, technical stack, final colours/fonts, full app.
