> **Codex migration note (2026-11-24):** Stage 14 was approved by the owner. Release Readiness Step 1 is underway but NOT verified. Read [AGENTS.md](AGENTS.md) and [Codex Start Here](docs/CODEX_START_HERE.md). Public release remains NO-GO.

# Invisible Borders — C1 Ink Riot · Stage 14 Handoff

**Five-round, locally playable pre-release research prototype. Public release: NO-GO.**  
The owner approved Stage 13's QA audit and authorized **Stage 14 handoff preparation only**. No public deployment, platform, or spending is authorized.

## Play what exists now

Open `INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html` (self-contained HTML) in a browser. The file contains the current five-round test UX, C1 artwork, selected/extra/missed result states, progress checkpoints and personal atlas. It is **not** a built React release or a genuine rotating Daily.

For a stable local browser origin, from the extracted project folder run:

```bash
python3 -m http.server 8808 --directory .
# open http://localhost:8808/INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html
```

On Windows, `python -m http.server 8808 --directory .` usually works if Python is installed.

## Read before modifying or deploying

1. [`docs/RELEASE_NOTES.md`](docs/RELEASE_NOTES.md) — actual feature status and limitations.
2. [`docs/OPERATIONS.md`](docs/OPERATIONS.md) — Windows/VS Code and cross-platform setup, source updates, tests and *conditional* release procedure.
3. [`docs/RELEASE_GATES.md`](docs/RELEASE_GATES.md) — every mandatory blocker and evidence needed to close it.
4. [`docs/HANDOFF_CHECKLIST.md`](docs/HANDOFF_CHECKLIST.md) — files, acceptance, next actions.
5. [`docs/QA_REPORT.md`](docs/QA_REPORT.md) and [`docs/CONTENT_AUDIT.md`](docs/CONTENT_AUDIT.md) — full Stage 13 evidence.

## React source — not yet build-verified

The uncompiled React 19 / TypeScript / Vite 8 application is in `src/`. On a machine with npm registry access, follow `docs/OPERATIONS.md`: **create and commit a missing lockfile**, run a clean install, full typecheck, lint, tests, compiled browser checks and `npm run build`. **These have not passed in the current environment**; the earlier attempt failed because npm packages were unavailable. A standalone HTML browser test does not prove production readiness.

The approved game mechanic is 12–16 candidate territories per round, Claim & Lock, SELECT/MOVE map controls, and deterministic baseline-adjusted F₀.₇ score. The 5 fixed CLDR 49 test rounds and the **legacy low-resolution geography** are explicitly provisional.

Run `python3 tools/stage14_handoff_verify.py` to check package presence, hashes and no-go status. This does **not** approve a deployment.

## Source-of-truth

- Stage approvals: `docs/DECISION_LOG.md` and `docs/PROJECT_STATE.md`.
- Design: `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md`, `docs/DESIGN_SYSTEM.md`.
- Rules: `docs/GAME_RULES.md`, `docs/SCORING_EXAMPLES.md`.
- Content: `public/data/geo/stage11_five_rounds.json`, `public/data/geo/stage11_reveal_copy.json`.
- Geometry: `public/data/geo/stage9_lowres_preview.json` — **never publish this as approved 1:50m geometry**.

The nine user-provided visual inspiration images are available in an **optional, separately distributed private reference pack**; they are not included in the application source package or public assets. See `docs/PRIVATE_REFERENCES_NOTE.md`.

**Next owner action:** review and approve the Stage 14 *handoff package*. Any later public launch requires separately verified P0 gates and a **new, explicit deployment approval**.


## Release-readiness phase (after Stage 14 owner approval)

Begin with [`docs/RELEASE_READINESS_ROADMAP.md`](docs/RELEASE_READINESS_ROADMAP.md). **Step 1** documents the npm build blockage and the connected-machine verification process in [`docs/RELEASE_STEP_1_BUILD.md`](docs/RELEASE_STEP_1_BUILD.md). This handoff remains **NO-GO**; no publication is approved.
