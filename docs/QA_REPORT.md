# Invisible Borders — Stage 13 Quality, Fairness and Release-Readiness Report

**Date:** 2026-11-23  
**Owner gate:** Stage 12 has been approved (“approve and continue”). Stage 13 delivered for review; **do not proceed to Stage 14 without approval**.  
**Working product:** C1 Ink Riot five-round, local-browser, fixed-content research prototype.  
**Release verdict:** **NO-GO FOR PUBLIC DEPLOYMENT**. This is a verified **standalone-browser UX prototype**, *not* a verified compiled React/Vite release candidate.

## Executive assessment

The essential five-round interaction, keyboard-accessible country list, scoring, reveals, local atlas representation and graphic system work in the standalone preview. The user's critical readability defect from Stage 11 remains corrected at mobile sizes. Stage 13 corrected an additional factual copy error in Round 5.

However, production build verification, official geography, raw-source integrity and independent editorial review are still **hard release blockers**, alongside actual mobile/screen-reader testing and a genuine rotating Daily. Approval of this Stage 13 report **cannot** be construed as public launch clearance.

## Verification matrix

| Area | Evidence and test | Result | Scope limitation |
|---|---|---|---|
| Browser journey and responsive layouts | `tools/stage13_browser_qa.py`, `design/stage13/browser_qa_results.json` | **PASS 99/99** | Standalone browser using injected in-memory storage, *not* compiled React |
| Existing Stage 12 regression | `tools/stage12_browser_checks.py` | **PASS 72/72** | Synthetic browser DOM; repeated checks not independent participants |
| Keyboard, forced colors, collected atlas | `tools/stage12_release_smoke.py` | **PASS 9/9** | Browser smoke, not human AT evaluation |
| Targeted control contrast | `tools/stage12_contrast_check.py` | **PASS 12/12; minimum 6.52:1** | Selected colour pairings only, not site-wide WCAG |
| Scoring calculations and lock rules | `tools/stage10_engine_check.cjs` | **PASS (engine assertions)** | Pure logic; not a deployed runtime |
| Scoring fairness/exhaustiveness | `tools/stage13_fairness.cjs` | **PASS 65,536 unique selection sets** | Reveals a zero-score risk, discussed below |
| Local model checkpoint | `tools/stage11_persistence_check.cjs` | **PASS 20/20** | Simulated localStorage, not actual file/origin refresh |
| Question fixture structure | `tools/stage11_content_checks.py` | **PASS 223 checks** | Does not establish primary-source integrity |
| CLDR reference-value comparison | `tools/stage13_content_qa.py` | **PASS 80/80 answer classifications** | Manual source transcription, not second editor or source checksum |
| Legacy geometry structural join | `tools/validate_stage9_geography.py` | **PASS 584/584** | Older low-resolution dataset, no official 1:50m/dispute review |
| TS source syntax | Global TypeScript `transpileModule` | **PASS 9/9 TS/TSX sources** | No full module-resolution typecheck |
| `npm run build` | `design/stage13/logs/npm_build.log` | **FAIL / BLOCKER** | Dependencies absent; TypeScript cannot resolve `react` and JSX types |
| Full compiled React E2E, Vitest, eslint, dependency scan | Not runnable without installed npm dependencies / lockfile | **BLOCKED** | No reported passing result |
| Original source SHA256 and independent human reviewer | Fetch blocked; no separate reviewer | **BLOCKED** | Final answer provenance unsigned |
| Physical Android/iOS/AT/real-origin performance | Not available in current workspace | **BLOCKED** | Cannot infer from headless Chromium |
| True rotating daily game | Five fixed repeated prompts | **NOT IMPLEMENTED** | Must not call this a published Daily |

## What the additional Stage 13 browser QA exercised

Seven viewports: **320, 360, 390, 430, 854, 1000 and 1440 CSS px**. Checks include readable territory controls and UNDO/CLEAR, initial Lock-disabled state, selection ARIA state, overflow, runtime errors, *perfect 1,000/1,000*, Skip=0, Claim All=0, keyboard Space toggle twice, committed result irreversibility, five-round score total, collected atlas and unsaved practice replay. Reduced-motion and forced-colours modes received separate smoke checks.

Source files and logs live under `design/stage13/`. The run creates actual screenshots in `design/stage13/previews/`.

## Scoring fairness — not a software defect, but a product risk

The approved baseline-adjusted F₀.₇ model is deterministic and monotonic: adding a correct country cannot reduce a score, adding an incorrect country cannot increase one, all-correct=1,000 and select-all=0.

For the project's regular **16 candidates / 8 correct** example, enumerating all **65,536 possible selected subsets** gives:

- **49,319 zero-score selections (75.25%)** under a *uniform-over-subsets* random-choice simulation.
- Mean score across those random subsets **39 / 1,000**.
- Choosing just one genuinely correct country, no extras: **0**.
- Choosing four correct countries, no extras: **384**.

These results do *not* measure real player behaviour or real difficulty. They explain why beginners may feel the game is harsh even when they correctly identify some locations. This is an **owner-approved scoring design**, so Stage 13 did not change it. **Priority P1 for player testing** before deciding on launch.

## Visual critique from actual screenshots

### P1 — Large answer-reveal scroll distance

The 16-place candidate list sits above the score and explanation, so on narrow phones the result panel appears lower down. The layout is readable, but it reduces the immediacy of the payoff. **Suggested fix:** on lock, move focus/scroll to the result heading, and optionally collapse the candidate roster while leaving a clearly labelled “Inspect all places” control. Verify focus preservation and screen-reader reading order; do not introduce hidden answer information.

### P1 — Geographic view is very small on phones

At world scale, some 12–16 eligible polygons are too small for reliable finger selection; the accessible list is necessary. Existing Singapore/Bahrain markers are approximate and not a substitute for official geography. **Suggested fix:** official 1:50m geometry, geography-aware zoom-to-selection and explicit minimum touch targets, with the text list as first-class input.

### P2 — Serious category repetition

Five calendar-week questions using the same 16-place model feel like a technical demo rather than five different surprises. The game needs independent, well-researched categories before a rotating Daily can be engaging.

### P2 — Prototype/developer affordances in the shell

The normal app includes a “Preview error state” debug button and Stage 11 version text. It is appropriate in a development review, not a final public landing. **Remove/gate behind development mode** before release, update version/edition labels and test the real error boundary.

### P2 — Visual craft gap versus art references

The original night-tram and landscape scenes materially improve the identity, but they remain cleaner and more vector-like than the owner's rich painterly references. The map is still appropriately crisp. **Suggested fix:** refine custom lettering and illustrated narrative accents without adding texture to the hit-test geometry or sacrificing label contrast.

### P3 — Score-entry animation transient opacity

During the first ~400ms of reveal, animated numerical type is temporarily translucent. A static capture may look faint despite the final high-contrast colour. **Suggested fix:** avoid fading the score's opacity if further tests demonstrate readability issues; reduced-motion is already implemented.

## Technical and release audit

**Production build:** `npm run build` fails at TypeScript compilation because `node_modules` are absent (`Cannot find module 'react'`, JSX typings). `curl` to official upstream GitHub returns DNS resolution failure. The build has **not** been demonstrated; no claim of compiled browser E2E, LCP, actual FPS or bundle-size measurements is justified. A reproducible lockfile is also missing.

**Asset budget:** Stage 12's two authored WebPs total **184,298 bytes**, with each source image **1280×680 px**. The self-contained HTML preview increased by approximately **637,361 bytes (88.8%)** between Stage 11 and Stage 12, partly reflecting embedded data/art duplication. This is an offline preview size comparison, **not a production JavaScript bundle metric**.

**Geography:** The Natural Earth 1:50m v5.1.1 release is published, but not integrated. The legacy 177-feature world map and 32-code roster pass structural checks with two point fallbacks (`SG`, `BH`). No definitive overseas/disputed-boundary audit exists. Default Natural Earth country boundaries are *de facto* and need an explicit policy. This is **P0 before release**.

**Data:** All 80 selected-answer slots agree with manually transcribed rules in the official release-49 weekData; primary bytes, raw SHA256, and second-editor review remain missing. See `docs/CONTENT_AUDIT.md`. The question wording keeps software locale defaults distinct from observed practices and national law. **P0 before release**.

**Persistence and privacy:** Checkpoints and atlas data are local-only, best-effort, with no login/backend. Reopening and date rollovers have been checked in a model simulation; real-origin refresh/storage-quota/browser-private-mode verification is not complete. No live networking or sharing service is advertised. **P1 validation before release**.

**Accessibility:** DOM roles, labels, keyboard alternatives, reduced motion and selected contrast states are present, but manual VoiceOver/TalkBack/NVDA and 200%-400% browser zoom checks are still needed. **P0 before release**.

**Licenses:** Source metadata identifies Unicode CLDR under the Unicode license and Natural Earth as publicly available. Source data should be re-fetched and archived with notice, hashes and licence terms; original Stage 12 images are generated from included SVG source and do not require redistribution of third-party font files. Dependencies cannot yet be security/licence-audited without installation/lockfile.

## Must-fix blockers, ranked

| ID | Severity | Action before any public deployment |
|---|---|---|
| QA-01 | **P0** | Fetch and integrate official Natural Earth 1:50m 5.1.1; hash it and complete authoritative geometry/territory/dispute audit |
| QA-02 | **P0** | Install locked npm dependencies, pass real TypeScript build, Vitest, lint, compiled Playwright E2E and basic dependency audit |
| QA-03 | **P0** | Archive pinned CLDR 49 original bytes/SHA256; independent editor signs off all five country rosters and wording |
| QA-04 | **P0** | Verify responsive touch UX and screen readers on real devices; test focus, zoom, and complete results |
| QA-05 | **P0 for public Daily** | Implement dated rotating editions with adequate diverse independently researched questions and correction policy |
| QA-06 | P1 | Test score distribution/near-zero feedback with real novice players before modifying approved model |
| QA-07 | P1 | Improve reveal navigation and results focus on 320px–390px phones |
| QA-08 | P2 | Remove developer controls from public surface; clarify deployment base path; validate all source attribution links |

## Gate recommendation

**Approve Stage 13 as a documented QA audit of the pre-release pilot, NOT as a deployment clearance.** Continue to Stage 14 only to prepare an offline/local handoff and an explicit checklist for unblocking the release. **Do not deploy, claim production readiness, or silently waive any P0 item** without a later, evidenced, owner-approved review.

**Concrete approval question:** “Approve the Stage 13 NO-GO audit, keeping all P0 release blockers open?”
