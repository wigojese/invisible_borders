# Codex project instructions — Invisible Borders

## Project identity and status
- The owner completed and approved Stages 0–14. The deliverable is a **pre-release pilot**, not a publishable product.
- Preserve the approved **C1 Ink Riot / Direction C** visual style (bold typographic cartographic posters, tactile print textures) and the five-round Claim & Lock UX.
- Preserve SELECT/MOVE controls, accessible territory list, answer locking, baseline-adjusted F0.7 score, and Personal Atlas unless the owner explicitly approves changes.
- **PUBLIC RELEASE = NO-GO. Do not deploy, publish, connect a domain, purchase services, or claim independent sign-off.** The owner must authorize a future deployment separately.

## Current work scope and approval gates
- Current task is **Release Readiness, Step 1: compile and verify actual React/Vite source**. The source is in `src/`; the standalone `INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html` is only an offline reference, never build evidence.
- Read, in order: `docs/CODEX_START_HERE.md`, `docs/RELEASE_GATES.md`, `docs/RELEASE_READINESS_ROADMAP.md`, `docs/RELEASE_STEP_1_BUILD.md`, `docs/OPERATIONS.md`, `package.json`.
- Complete **Step 1 only**, show verifiable evidence and a list of changed files, then **STOP** and ask the owner exactly one short question: **“Approve Step 1 build verification, or request changes?”**
- Do not proceed to Natural Earth integration or other release steps without explicit approval. If blocked, record the actual error and stop; do not pretend that a standalone HTML check satisfies the BUILD gate.

## Build / test integrity
- In a connected environment, create `package-lock.json` if absent, inspect the dependency tree, run `npm run release:verify-build`, preserve full logs and `result.json` under `docs/release-evidence/build/`.
- If checks fail, make the smallest justified repairs and rerun affected checks. Do not use `--force` or `--legacy-peer-deps` without explicit disclosure and approval.
- Separate outcomes: `npm ci`, TypeScript, ESLint, Vitest, Vite compiled build, Playwright against `vite preview`, dependency security and licenses. Never report a check as passed without having run it.
- No rework of approved visuals, scoring, content or project scope during Step 1 unless genuinely required by the build and explicitly described.
- Do not alter `docs/release_gate_status.json` to say gates passed unless every required piece of evidence is genuinely present and independently reviewed. **No change of administrative gate status can authorize publication.**

## Working style
- Maintain concise progress summaries; prioritise root-cause diagnosis, reliable fixes and evidence over re-explaining the full history.
- Commit changes on a dedicated feature branch, avoiding unrelated refactors. Never push or merge without the owner's permission.
- When work is ready for review provide: changed files, commands run, pass/fail table, artifact/log paths, unresolved blockers, and one short approval question.
