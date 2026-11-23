# Invisible Borders — Stage 14 Hand-off Notes

**Edition:** Stage 14 handoff candidate • **Date:** 2026-11-23  
**Decision:** **NO-GO for public deployment** • **Stage 13:** owner-approved as an audit, *not* a launch authorization.  
**What this package is:** an offline, playable five-round research pilot plus the uncompiled React/Vite/TypeScript source, design assets, prior approvals, testing evidence, and operations/release-gate instructions.

> Approval of this handoff does not grant permission to deploy. No deployment platform has been selected or connected, no public site has been changed, and no commercial service has been used.

## What is actually usable today

- `INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html`: self-contained browser prototype. Five fixed, source-inspected CLDR 49 rounds; Claim & Lock; SELECT/MOVE, zoom and territory-list input; scoring and source-attributed reveal; locally saved progress and personal atlas; C1 Ink Riot art. The Round 5 wording correction from Stage 13 is included.
- `src/`, `public/`, `index.html`, `package.json`: React 19 / Vite 8 / strict TypeScript **source**, not a verified bundled production build.
- `docs/`: approved concept, rules, visual system, architecture, content policy, release audit, and owner decisions.
- `design/stage13/`: evidence from earlier standalone-browser QA and content comparisons.
- `docs/OPERATIONS.md`, `docs/RELEASE_GATES.md`, `docs/HANDOFF_CHECKLIST.md`: reproducible handoff and conditional runbooks.

## What is not certified, shipped, or implemented

1. **Geography:** uses a legacy, coarser Natural Earth preview source. Official Natural Earth **1:50m v5.1.1** data has not been obtained, checksummed, integrated, or manually checked for crosswalk/disputed-boundary/territory choices.
2. **Production build:** `node_modules/` and a lockfile are absent. Full React/TypeScript typecheck, lint, Vitest, compiled Playwright, dependency audit, and `npm run build` have **not** passed. Browser preview success is not equivalent to a production build.
3. **Editorial integrity:** all five CLDR 49 round answer sets matched the manual published-rule comparison (80/80), but original raw bytes/SHA256 and a second independent editor's sign-off are absent.
4. **Daily content:** the five calendar/weekend rounds repeat. Real date-indexed, diverse, independently sourced daily editions and correction policies are not implemented.
5. **Device and accessibility QA:** headless/browser inspection cannot stand in for physical Android/iOS testing, screen-reader checks, 200–400% zoom, actual origin storage/rollovers, or representative performance profiling.
6. **Game-balance concern:** the owner-approved F₀.₇ baseline-adjusted rule returns zero on 75.25% of uniformly sampled subsets in the 16/8 test case. This is *not* a prediction about actual players; study novice reactions before changing the rule.

## Key prior evidence (not rerun production certification)

| Evidence | Previously reported result | Scope caveat |
|---|---:|---|
| Stage 13 standalone browser QA | 99/99 | HTML prototype + synthetic storage, not React E2E |
| Source-rule comparison | 80/80 | Separate manual transcription, not independent editor or authenticated raw digest |
| Scoring state-space | 65,536 outcomes checked | Exhaustive 16-place, eight-correct case |
| Targeted contrast | 12/12, minimum ratio 6.52:1 | Limited predefined controls, not whole-site WCAG certification |
| Legacy map crosswalk structure | 584/584 | The older fixture, **not** approved 1:50m geography |
| Production React build | **BLOCKED** | npm dependencies and lockfile unavailable |

See `docs/QA_REPORT.md`, `docs/CONTENT_AUDIT.md`, and `design/stage13/` for exact details and limits. Do not convert the above to an unqualified “tests passed” statement.

## Deliberately deferred (not acceptance failures for this research pilot)

Cloud accounts, leaderboards, subscriptions, live duels, backend persistence, multilingual copy, achievements, and analytics tracking. None is implicitly approved for a later build.

## Owner handoff order

1. Play the **offline Stage 12 HTML**; verify the five-round interaction and C1 appearance, especially at mobile widths.
2. Read `docs/RELEASE_GATES.md` and `docs/QA_REPORT.md` before any release planning.
3. On a network-enabled development machine, follow `docs/OPERATIONS.md` to create a lockfile and run compiled build/test commands; record evidence rather than checking boxes prematurely.
4. Replace provisional content and geography only after obtaining original sources, verification and editor sign-off.
5. Obtain *separate, explicit owner authorization* for a specific platform and a specific release artifact. Stage 14 approval alone is never such authorization.

**Final handoff decision:** owner approval of Stage 14 is approval of **documentation, source package and constrained pilot**, not permission to publish an unverified application.
