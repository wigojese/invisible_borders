# Prompt for Claude Code — Release Readiness, Step 1 only

We are continuing the approved Invisible Borders Stage 14 HANDOFF, not restarting the product. Public release is **NO-GO**, and you have **NO** permission to deploy or publish anything.

Read these files in order: `docs/RELEASE_GATES.md`, `docs/RELEASE_READINESS_ROADMAP.md`, `docs/RELEASE_STEP_1_BUILD.md`, `docs/OPERATIONS.md`, `package.json`, `tests/shell.spec.ts`, `playwright.config.ts`.

Your only task is to resolve and independently demonstrate the **BUILD** release gate using the actual React/Vite source in `src/`. Do not mistake the standalone offline HTML for a production build. On a connected development machine:

1. Inspect installed Node/npm versions and declared dependencies.
2. Create and inspect `package-lock.json` from the upstream registry if absent; don't use force/legacy-peer-deps without reporting the conflict.
3. Run `npm run release:verify-build` and preserve evidence under `docs/release-evidence/build/`.
4. If it fails, repair the minimum necessary source or configuration and rerun every affected test. Keep React/Vite build, TypeScript, ESLint, Vitest and compiled Playwright results separate.
5. Record unresolved security/license issues and any uncertainty, no claims of independent review without a genuine second reviewer.
6. Leave all other P0 gates blocked and `deploymentAuthorized: false`.

At the end show exactly: summary, changed files, pass/fail table, log location, unresolved findings. Then **STOP**. Ask one short question: **“Approve this Step 1 build result or request a fix?”** Do not progress to geography until explicitly approved.
