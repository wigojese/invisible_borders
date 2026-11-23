# Codex continuation — Invisible Borders

**Updated:** 2026-11-24. This document exists to transfer the project from a ChatGPT project-building conversation into a Codex development environment.

## Where the work stands
- **Stages 0–14: approved and completed** as a handoff of a pre-release pilot.
- **Public release status: NO-GO**, explicitly reaffirmed by the owner. No public deployment authorized.
- **Release Readiness: Step 1** has been investigated and partially prepared, but **not completed** due to unavailable npm-registry access in the previous execution environment.
- This ZIP incorporates the most recent **Release Step 1 updated project**, not the older Stage 14 archive. It includes updated build verification scripts and current tests; you must not discard these by substituting earlier copies.
- The original visual reference images are in an optional private pack, not public assets. Do not publish or redistribute them.

## Product and approved decisions
- Game: `Invisible Borders`, a five-round mobile-first geography/cultural-conventions game. Players claim eligible places and lock selections; reveals distinguish HIT, EXTRA, MISSED.
- Visual direction: **C1 Ink Riot** (Direction C, bold poster cartography), dramatically expressive typography, textured risograph/paper layers, but clean and legible map semantics. Refer to `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md` and `docs/DESIGN_SYSTEM.md`.
- Mechanics: 12–16 candidates per round; SELECT and MOVE modes; undo/clear; accessible list; deterministic baseline-adjusted F0.7 score; local progress and personal atlas. Do not change without owner feedback.
- Stack selected: React 19, Vite 8, strict TypeScript, SVG geographic mapping, Zod, Vitest, Playwright.
- Five prototype questions: sourced to CLDR 49, but not yet independently reviewed and not yet a diverse rotating Daily.

## Precisely what to do next (release Step 1)
1. Inspect the source and release documents: `docs/RELEASE_GATES.md`, `docs/RELEASE_READINESS_ROADMAP.md`, `docs/RELEASE_STEP_1_BUILD.md`, `docs/OPERATIONS.md`, `package.json`, `tests/shell.spec.ts`, `playwright.config.ts`.
2. Verify the Node and npm versions and whether the npm registry is reachable. Enable only the package-manager network access required for the task when permitted in the environment.
3. Generate and inspect the missing npm lockfile using `npm install --package-lock-only --no-audit --no-fund` (if still absent).
4. Run `npm run release:verify-build`. It should cover clean install, strict types, lint, unit tests, actual production build, compiled Playwright smoke tests, dependency and security checks.
5. Fix any *verified* build errors and rerun the relevant tests. Preserve actual machine-readable output and full logs. Do not claim the build gate passed without build evidence, and don't claim independent code review if none occurred.
6. Show a concise report and **STOP for owner approval**. No other release steps yet.

## Mandatory remaining release gates
- Official Natural Earth 1:50m data integration.
- Verified geographic ISO/country/territory crosswalk.
- Successful clean compiled npm production build and test suite (**current step**).
- Raw CLDR 49 source checksums and a separate independent factual/editorial sign-off.
- Genuine diverse date-based Daily rotation and archived/reproducible content.
- Physical iPhone and Android testing and accessibility audit.
- Separate **explicit** owner permission naming deployment target and final artifact.

## Source-of-truth map
- `AGENTS.md` — behavioral constraints for Codex.
- `docs/RELEASE_GATES.md` and `docs/release_gate_status.json` — release restrictions and blockers.
- `docs/RELEASE_STEP_1_BUILD.md` — current blocker and exact verification procedure.
- `docs/RELEASE_READINESS_ROADMAP.md` — later steps, all approval-gated.
- `docs/PROJECT_STATE.md` and `docs/DECISION_LOG.md` — prior approvals and project status.
- `src/` — actual React application.
- `public/data/geo/` — provisional geographic/content assets.
- `INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html` — offline proof of concept only; not a compiled release.

## Suggested first Codex message

> Continue the existing Invisible Borders project. Read AGENTS.md and docs/CODEX_START_HERE.md first, then the referenced build and release documents. Perform **Release Readiness Step 1 only**: make the React/Vite/TypeScript project cleanly installable, reproducibly compile it, run the full production verification script, fix verified build errors, and preserve actual logs and evidence. Do not change approved visual direction or gameplay, waive release blockers, push/deploy/publish, or start Step 2. When complete, report files changed, tests actually run, pass/fail status, unresolved issues and ask exactly one short question requesting my approval. Stop until I reply.
