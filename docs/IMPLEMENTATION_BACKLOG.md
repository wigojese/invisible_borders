# Invisible Borders — Stage 7 Implementation Backlog
## Proposed scope only; Stage 8+ tasks are LOCKED until their respective approvals

**Current status:** Stage 7 for review, no production scaffold.  
**Proposed foundation:** Vite 8 + React 19 + strict TypeScript + Zod 4, SVG country paths created offline with D3-geo, local immutable question packs, no backend.

**Priority legend:** P0 = required for a working and honest pilot, P1 = important quality/UX, P2 = after first verified release. **No task below is authorised for execution by this document alone.**

### Stage 8 — Running shell and initial design implementation

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| ARCH-801 | P0 | Scaffold Vite + React + strict TS with supported pinned dependencies | `npm ci`, typecheck, build verified |
| ARCH-802 | P0 | Apply approved Stage 5 visual tokens, global font fallback, CSS separation | actual 320/360/390/430/1000px screenshots |
| ARCH-803 | P0 | Shell flow with declarative components and clearly fictional mock data | no false source claims; keyboard navigation |
| ARCH-804 | P0 | Set up formatter, linter, unit runner, Playwright smoke runner | meaningful passing shell suite |
| ARCH-805 | P1 | Static assets, fallbacks, size inspection, no secret config | build asset report |

**Do not touch real geography integration here. Gate:** approve polished shell and 360px opening poster.

### Stage 9 — Actual country geometry + selection instrument

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| GEO-901 | P0 | Retrieve and hash-persist Natural Earth 50m v5.1.1 authoritative archive | source hash, licence and version provenance |
| GEO-902 | P0 | Build manual CLDR->Natural Earth identifier crosswalk | no fuzzy name joins; 16/16 match on each pilot |
| GEO-903 | P0 | Generate deterministic projected/simplified SVG path pack + index | geometry checksum, visible shape comparisons |
| GEO-904 | P0 | Real polygon SELECT/MOVE controls with canonical ID state | click/touch/tap/zoom selection invariant tests |
| GEO-905 | P0 | Country list parity, microstates/remote islands/insets | actual device-style tests + screenshots |
| GEO-906 | P1 | Patterned accessible true/false/missed/extra states | visible and text-readable status legend |
| GEO-907 | P1 | Document disputed boundary and overseas-region exceptions | editorial signoff / exclusions |

**No finished five-round game implied. Gate:** approve map selection and small-region fallback.

### Stage 10 — Pure scoring + factual reveal + transitions

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| GAME-1001 | P0 | Type-safe scoreRound F₀.₇ module | exhaustive subsets / monotonicity / baselines |
| GAME-1002 | P0 | Guarded reducer across round/lock/reveal | double submit + locked edits fail safely |
| GAME-1003 | P0 | Actual fixture round from eligibility roster | selected->results->explanation verified |
| GAME-1004 | P0 | DOM/animation layers: art never interferes with map | reduced-motion and regular reveal captures |
| GAME-1005 | P1 | Source/evidence disclosure with plain text links | verified version and scope wording |

**Gate:** approve score explanation and reveal timings.

### Stage 11 — Full Daily + pack publication + local continuity

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| DATA-1101 | P0 | Research two additional non-fictional source-backed mapped rounds | five accepted editorial records; no invented answers |
| DATA-1102 | P0 | Build/publish validation pipeline, pinned hashes and exclusion gates | deliberate bad fixtures rejected |
| DATA-1103 | P0 | Explicitly approve local vs UTC Daily boundary and seed policy | deterministic fixtures incl DST/midnight |
| DATA-1104 | P0 | Five-round Daily + skip, locked review, atlas | responsive browser E2E complete |
| DATA-1105 | P0 | Local storage versioning + corruption recovery | reload, quota, stale version handled |
| DATA-1106 | P1 | Spoiler-free share text without account/analytics | no user data or answers in URL |

**Blockers:** only three content-verified rounds exist currently; none mapped yet. **Gate:** approve factual five-round pilot.

### Stage 12 — Illustration, material craft and motion

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| ART-1201 | P0 | Original C1 opening/poster/reveal illustrations | visual critique against nine user references |
| ART-1202 | P0 | Carefully authored typographic variants and licensed fonts | redistribution/attribution audit |
| ART-1203 | P0 | Optimized textures, functional map crispness | mobile transfer and legibility audits |
| ART-1204 | P1 | Map fracture/overprint reveal + reduced-motion equivalent | compare real browser captures |
| ART-1205 | P1 | Review complexity across 5 rounds and background variants | style consistency/reading pace |

**Gate:** approve final artistic treatment, never compromise geography evidence.

### Stage 13 — QA and factual release blockers

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| QA-1301 | P0 | Independent editorial crosscheck of all answers and citations | signed content checklist |
| QA-1302 | P0 | Accessibility audit: keyboard, focus, screen reader, contrast, 200% text | recorded findings, fixes, residual exceptions |
| QA-1303 | P0 | True mobile touch/zoom/microstate tests and browser matrix | devices tested named; no guesses |
| QA-1304 | P0 | Security/privacy review: no secrets, XSS-safe content rendering, CSP | observable checklist |
| QA-1305 | P0 | Performance audit and first-load/asset/network budgets | measured outcomes, not target claims |
| QA-1306 | P1 | Factual corrections and data-version upgrade path | documented rollback protocol |

**Gate:** approve release readiness only if P0 blockers resolved.

### Stage 14 — Deployment and owner handoff

| ID | Priority | Deliverable | Acceptance evidence |
|---|---|---|---|
| REL-1401 | P0 | Owner-approved static hosting, domain and configuration | owner confirmation; never invent credentials |
| REL-1402 | P0 | Build/deploy, HTTPS smoke, cache and SPA fallback | real verified URL |
| REL-1403 | P0 | Reproduction docs, source/data licenses, rollback and update steps | first-time setup works |
| REL-1404 | P1 | Versioned archive/backups | integrity verified |

**Gate:** final acceptance/handoff.

---

## Cross-cutting architectural acceptance rules

1. **Source-first:** not one factual-map round ships without source-version/license, 16/16 crosswalk and independent editorial approval.
2. **Single identity:** region code is the only input/scoring join key; visual map geometry is never read back to determine which answer is correct.
3. **Art != evidence:** texture/riso layers must remain noninteractive and never modify geographic outlines or selection footprints.
4. **Stop gates:** at the end of every stage show real working artifacts, checks and limitations; ask exactly one specific approval question; stop.
5. **No unauthorized additions:** multiplayer, account, ads, paywall, cloud API, dynamic cultural claims and open-ended map drawing are not part of the approved MVP.

## Suggested next task sequence after Stage 7 approval

**Stage 8 only**: scaffold/build actual opening shell, CSS/tokens + smoke checks. Do not import world-country polygons or wire up source answers until Stage 9. Continue documenting all decisions in `docs/PROJECT_STATE.md`, `DECISION_LOG.md`, `BUILD_LOG.md`, `NEXT_SESSION.md`.
