# Release Readiness — Step 1: Production Build & Dependency Integrity

**Status (2026-11-23): PARTIAL — BLOCKED on npm installation. NO-GO for release.**

## Scope

Reproducibly compile the actual React/Vite/TypeScript game, run its tests on the compiled bundle, and preserve evidence. This is a prerequisite for reliable work on other release gates.

## Direct inspection of Stage 14 handoff

- Node v22.16.0 and npm v10.9.2 exist in the current workspace; Vite 8's Node minimum is met.
- `package.json` exists with React 19, Vite 8, TypeScript, Vitest and Playwright declarations.
- `package-lock.json` and `node_modules/` **do not exist**. The app has no compiled `dist/` output.
- `npm install --package-lock-only` did not complete within this environment. A separate `curl` check failed DNS resolution for `registry.npmjs.org`.
- Local `tsc -b` fails on missing React/JSX declarations; this is expected before installing dependencies and does **not** establish whether other TypeScript errors exist.
- The existing `tests/shell.spec.ts` was stale (expected Stage 8 mock content). It has been rewritten to test the five-round game and persistence, and `playwright.config.ts` now points to `vite preview` of `dist/` rather than the Vite dev server.
- `tests/engine.test.ts` adds scored-rule and lock-state regression checks. `vitest.config.ts` separates Vitest `*.test.ts` unit tests from Playwright `*.spec.ts` browser tests.
- `tools/verify_release_build.mjs` now produces machine-readable build evidence; its offline inspection correctly reports `BUILD gate: BLOCKED`. **These added tests and tool scripts have not yet been run with npm dependencies.**

## Running on your Windows computer in VS Code (recommended)

1. Extract the updated project ZIP into an ordinary local folder (e.g. `Documents\\invisible-borders`). Open that folder in VS Code, then open **Terminal > New Terminal**. In online Claude Code, use a connected project session with the same unpacked files instead.
2. Verify Node.js (`node -v`) meets Vite 8's supported versions (Node 22.12+ or 20.19+, or newer supported versions) and npm works (`npm -v`).
3. **One-time dependency lockfile creation** (requires the internet):

   ```powershell
   npm install --package-lock-only --no-audit --no-fund
   ```

   Ensure `package-lock.json` was generated and commit it with the project. Do not use `--force` or silently replace package versions when resolving conflicts. If this command fails, save the exact error and do not claim a build passed.
4. Install browser automation and run the entire verification suite:

   ```powershell
   npm run release:verify-build
   ```

   This script performs: `npm ci`, TypeScript check, lint, unit tests, Vite build, Playwright Chromium installation and compiled-browser tests, dependency-tree inspection, and npm security audit. It stops on the first failure. The compiled Playwright tests are configured to run against `vite preview` of the actual `dist/` build. It does **not** deploy.
5. Open `docs/release-evidence/build/<timestamp>/result.json` and related logs. If anything fails, share these files for targeted fixes. If all steps pass, have a second reviewer inspect the results and bundle before marking the BUILD gate independently verified. Script success alone does **not** change release status.

To run only an offline preflight:

```powershell
npm run release:inspect
```

An exit code of 1 is **expected** when package-lock, packages, or compiled artifact are absent. It is honest failure evidence.

## Exact success criteria for BUILD gate

- [ ] `package-lock.json` present and checked into source control
- [ ] Clean `npm ci` succeeds in a connected environment
- [ ] Typecheck passes (strict TypeScript)
- [ ] ESLint passes
- [ ] Vitest unit suite passes
- [ ] `npm run build` outputs deployable `dist/` without errors
- [ ] Playwright smoke checks run against **compiled** `vite preview`, including actual five-round gameplay and reload recovery
- [ ] Npm dependency/security review logs retained, material vulnerabilities resolved or explicitly reviewed
- [ ] Dependency licenses reviewed and documented (not yet automated)
- [ ] Build output hashes, source commit, runtime versions, reviewer and timestamp recorded
- [ ] Second person reviews evidence before release-gate status changes

## What this step does NOT resolve

Natural Earth 1:50m, country-code crosswalk, CLDR primary-file checksum, independent content review, genuinely rotating question bank, iPhone/Android accessibility, and deployment authorization. **All remain blocked/ungranted.**

## Developer-agent instructions

Read `docs/RELEASE_READINESS_ROADMAP.md`, `docs/RELEASE_STEP_1_BUILD.md` and `docs/RELEASE_GATES.md`. Do **only Step 1**. Use a connected environment, create a lockfile and run the verifier, fix failing build/tests **without altering the approved game rules or art direction**. Show exact commands, outputs, changed files and evidence. **Stop and ask: “Do you approve Step 1's verified build evidence?”** No deployment or later-stage work.
