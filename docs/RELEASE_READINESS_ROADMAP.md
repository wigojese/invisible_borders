# Invisible Borders — Release Readiness Roadmap

**Plan established 2026-11-23. Status: NO-GO. Stage 14 handoff approved, no deployment authorized.**

This is a NEW series of narrowly scoped, owner-approved work packages. It does not reopen the design approvals or release the game. **Do not proceed to the next step until the owner reviews the current step.** If a gate is blocked, report the exact problem and evidence; the owner may authorize continuing research without waiving the blocker. Administrative approval of a step is not verification of a P0 release gate.

## Work steps (approval-gated)

1. **Build & dependency integrity — CURRENT.** Establish `package-lock.json` from connected npm registry, run clean `npm ci`, strict TypeScript, lint, unit tests, compiled Vite build, compiled Playwright smoke tests, dependency and security review; independently review build evidence. See `RELEASE_STEP_1_BUILD.md`. **No publication.**
2. **Official Natural Earth 1:50m integration.** Download exact upstream release, record SHA256/license, generate stable paths, test small islands and multipolygons; maintain an explicit territory policy. **No false map source claims.**
3. **Geographic crosswalk audit.** Independently verify all candidate ISO/country/place joins against the actual map and marker fallback decisions, label disputes, and document boundaries. This is separate from simply drawing shapes.
4. **CLDR source provenance + second editorial review.** Obtain version-pinned CLDR 49 raw files; compute SHA256 and independently calculate 80 positive/negative classifications; review every wording/source caveat and get named reviewer sign-off. Requires someone other than the first author.
5. **Diverse, genuinely rotating Daily.** Research additional trustworthy question categories, create content manifest and deterministic date rotation, handle corrections, prevent accidental repeats, and confirm no fake randomness. Owner approves gameplay or scoring changes separately.
6. **Real-device and accessibility QA.** Test Android and iPhone, TalkBack/VoiceOver, keyboard desktop, focus, zoom, touch targets, reduced motion, persistence, performance. Log devices and defects. Emulators alone are not real-device evidence.
7. **Final release-candidate audit / separate publication authorization.** Rerun everything on a frozen artifact; obtain independent reviews; publish only if all P0 gates pass **and** owner explicitly names the deployment platform, domain, date and build hash in a separate authorization. **This step does not itself authorize deployment.**

## Gate rules

- Preserve all seven administrative gates in `docs/release_gate_status.json` as blocked/ungranted until there is independently reviewed evidence. The project itself remains `publicRelease: NO_GO` throughout this work.
- For each step: show actual changed files, test results, concrete blockers, a download, then ask **one short, specific approval question**. On revision requests, correct this step and repeat; do not silently move to another.
- Source code under `src/` is distinct from the standalone HTML pilot. Testing the pilot is not evidence that the React production bundle works.
- No secrets, credentials, purchases, deployments, domain changes or publishing are authorized by this plan.
