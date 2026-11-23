# Invisible Borders — Mandatory Release Gates

**Status on 2026-11-23: PUBLIC RELEASE = NO-GO.**

These are *blocking conditions*, not recommendations. Stage 8–13 approvals accepted design and pilot milestones while explicitly retaining every gate. The owner approved Stage 13 as a NO-GO audit and authorized Stage 14 *handoff preparation only*.

## P0 criteria, required evidence, and responsible review

| Gate | Status | Required verifiable evidence | Reviewer / authority |
|---|---|---|---|
| **GEO-50M** | BLOCKED | Download official Natural Earth 1:50m v5.1.1 from pinned upstream; archive original URL, version, SHA256 and license; convert to SVG; review islands/multipolygons, small places, overseas units and disputed-area display policy against exact question codes | GIS/data implementer + independent geographic reviewer |
| **BUILD** | BLOCKED | `package-lock.json` committed; clean `npm ci`, TypeScript check, lint, unit tests, compiled Playwright E2E, `npm run build`, and dependency/license/security inspection logged on a clean connected machine | Developer + second code reviewer |
| **CLDR-PROVENANCE** | BLOCKED | Obtain pinned CLDR 49 raw source bytes and SHA256; independently run extraction/`001` inheritance and alternative-case handling; compare all source fields | Content/data reviewer separate from author |
| **EDITORIAL** | BLOCKED | Second editor signs off all 5 questions, 80 selected classifications, exact wording, caveats, citations, review date and conflict resolution | Independent editor |
| **DEVICE-A11Y** | BLOCKED | Test real Android and iPhone; keyboard, VoiceOver/TalkBack/NVDA as applicable, 200–400% browser zoom, touch targets, focus after reveal, reduced motion, storage behavior, and representative performance | Device/accessibility tester |
| **DAILY-ROTATION** | BLOCKED | Publishable daily schedule with diversified, versioned, independently researched questions; repeat prevention, local day handling, reproducible corrections and archive rules | Content editor + product owner |
| **OWNER-PUBLISH** | NOT GRANTED | Owner explicitly approves **platform, domain, date, final build hash and deployment step** *after* all preceding P0 gates pass | Product owner |

**Release is never automatically authorized** by updating a file or making a tool report green. Technical verification and the separate owner decision both matter. No service secrets, domains, or credentials belong in this package.

## Important P1 issues before broad launch

- Test scoring harshness with novice players: baseline-adjusted F₀.₇ gives 75.25% zero outcomes under a uniform-subset model; consider onboarding, alternate feedback, or redesign **only with owner consent**.
- On Lock, move focus/scroll to a clearly labelled summary and offer an accessible “Inspect places” control; ensure no focus trap and no answer disclosure before locking.
- Verify touch access for very small islands/territories on mobile, keeping the list as a first-class interaction.
- Check that localStorage survives genuine browser navigation, private-mode restrictions, quota failures, date changes, and reopened sessions.
- Remove development-only “Preview error state” and stage/version artefacts from any public surface.

## Change control / launch procedure

1. Produce evidence and linked artefacts in `docs/release-evidence/` (new folder only when actual evidence exists).
2. Obtain independent content and cartographic sign-offs; record reviewers and dates.
3. Attach a reproducible clean-install build log, artifact SHA256, device test table and resolved P0 list.
4. Owner reviews the final candidate and issues **an explicit deployment approval** naming the target and artifact.
5. Only then follow the target-specific deployment instructions in `docs/OPERATIONS.md`, verify the live origin, and record a rollback point.
6. If *any* P0 finding reopens, stop release and return to review.

The machine-readable tracking ledger is `docs/release_gate_status.json`; it intentionally starts blocked. It is an administrative aid, not an authorization mechanism.
