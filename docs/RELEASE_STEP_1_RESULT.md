# Invisible Borders — Release Step 1 Review

**Date:** 2026-11-23  
**Owner authorization:** Stage 14 handoff previously approved. This audit begins a separate release-readiness process.  
**Disposition:** **PARTIAL / BLOCKED**. No compiled production application, no npm lockfile. All seven P0 release gates remain open/ungranted; deployment prohibited.

## Completed work

- Reopened Stage 14 source, release rules, README, game engine, and build/test configuration.
- Verified local Node v22.16.0 and npm v10.9.2 are present and compatible with published Vite 8 minimums.
- Verified missing `package-lock.json`, `node_modules`, and `dist/`; npm registry DNS lookup failed.
- Determined TypeScript compiler errors stem at least from missing React/JSX dependencies; further compiler errors cannot be ruled out until installed.
- Replaced stale Stage 8 Playwright expectations with tests for Stage 11 five-round gameplay, local checkpoint recovery and personal atlas.
- Switched Playwright to run against `vite preview` of compiled `dist/` instead of `vite dev`.
- Added Vitest discovery configuration to separate unit tests from Playwright tests.
- Added Stage 2 scoring and lock-state unit regressions.
- Added `tools/verify_release_build.mjs`, with a reproducible connected-machine pipeline, audit logs and refusal to auto-unlock any release gate.
- Added release-readiness roadmap and practical VS Code/online Claude Code instructions.
- Updated administration to record Stage 14 handoff approval, while preserving `publicRelease: NO_GO` and `deploymentAuthorized: false`.

## Verified results (this environment)

| Validation | Outcome |
|---|---|
| Project presence and required file audit | PASS |
| Node/npm compatible versions | PASS |
| New test/config files TypeScript syntax-transpilation | 4/4 PASS |
| Release verifier JavaScript syntax | PASS |
| Offline release preflight | **BLOCKED as expected** — lockfile, node_modules, dist missing |
| DNS lookup for registry.npmjs.org | **FAIL** — resolver unavailable |
| Clean `npm ci`, lint, Vitest, production build | NOT RUN — dependencies missing |
| Browser checks against compiled bundle | NOT RUN — no compiled bundle or installed Playwright dependency |
| Second code review & security/licence assessment | NOT COMPLETE |
| Public deployment | NOT AUTHORIZED |

Important: no green result here proves that the React application compiles successfully. These are useful *preconditions* and source-level fixes, not BUILD-gate completion.

## Next required action

On a connected development system, create `package-lock.json` with `npm install --package-lock-only --no-audit --no-fund`, then run `npm run release:verify-build`, inspect `docs/release-evidence/build/<timestamp>/result.json` and logs, fix failures, repeat and obtain second review. Keep the release as NO-GO.

**Workflow approval boundary:** do not start Step 2 geography in the same AI session unless the owner explicitly approves proceeding while BUILD remains blocked, or fully completes and approves Step 1 after reviewing evidence.
