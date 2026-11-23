# Stage 3 — Content data contract (editorial / design only)

**Status:** Stage 3 for approval, 2026-11-23. NOT implementation code, a production API, or confirmation of map-geometry integrity. Binding decisions: Stage 1 *Everyday Conventions*, English-first, five-round Daily; Stage 2 *Claim & Lock*, 12–16 named eligible places, baseline-adjusted F₀.₇ scoring, no timer. Direction C is separately approved at broad level; detailed visual explorations are reserved for Stage 4.

## 1. One clear principle

An answer is a **source-defined claim about a geographic code for an explicit version or date**, not a universal statement about a country's people. In a given round only the 12–16 **eligible codes** are scored. Unsupported/unknown codes cannot be treated as false.

## 2. Canonical geographic identity

- **Source identity:** Unicode CLDR `region` code (typically ISO 3166-1 alpha-2) for the three pilot rounds. This is the answer identity; names are display labels, not keys.
- **Map geometry identity:** Proposed Natural Earth **1:50m Admin-0 countries v5.1.1**, with a separately audited `regionCode -> geometryFeatureIDs[]` crosswalk. This **has not been downloaded or spatially tested**. `countries` layer can differ from `map units` (overseas areas); choose deliberately during a later implementation stage.
- **Disputes / special codes:** No automatic guessing from English names. Exclude missing geometry, inconsistent map units, politicized/ambiguous entities, and all pseudo-codes (`001`, `ZZ`, variant keys, broad macro-regions) from the selectable roster until manually resolved; label disputed display lines where necessary. Natural Earth's de facto conventions do **not** determine political recognition.
- **Islands:** Multiple geometries may map to a single scored code; a small-island inset and accessible text roster must address usability. Do not silently omit remote inhabited areas or assign their data to the mainland by proximity.
- **Territorial correctness:** Each source unit must match its display/selection unit; a claim about a single locality cannot be rendered as true for the whole country without explicitly changing the proposition.
- **Geometry acceptance test later:** 16/16 matched codes per pilot; no duplicates; correct click hit-tests; visible selected shape; no phantom/unmatched areas; political and overseas edge-case review recorded.

## 3. Content record (JSON fixture v1)

`data/pilots/three_pilot_questions.json` stores exactly three candidate, source-checked records. Each `pilotQuestions[]` entry includes:

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Stable `ib-cldr49-NNN` question ID |
| `status` | string | `A-content-verified / map-join-pending`; **not** production ready |
| `prompt`, `instruction` | strings | Show the CLDR version and correct meaning; no unqualified cultural universal |
| `eligibleTerritoryCodes` | string[] | Exactly 12–16 country/territory codes; **only these are scored** |
| `answerTerritoryCodes` | string[] | True subset determined from pinned source data |
| `classificationByCode` | object | Auditable key/value per eligible code (`sun`, `mon`, `sat`, etc.) |
| `criterion` | object | Source key + accepted value + inheritance/fallback method |
| `unit` | object | Geographic code system and present map-join status |
| `nEligible`, `nPositive`, `nNegative` | integer | Derived counts; require 3–9 positives and >=3 negatives |
| `territoryLabels` | object | Human-facing English labels; not used to determine truth |
| `editorial` | object | Reveal headline, accurate explanation, confidence category, coverage note |
| `provenance` | object | Source title/publisher, release date, accessed date, URL, version, licence, derivation, review statement |
| `publishBlockers` | string[] | Critical work needed before question can ship |

`data/pilots/cldr49_curated_source_excerpt.json` is a **manually transcribed, limited source-derived excerpt**, independently checked against the browser-rendered CLDR 49 raw text. It is not a fetched, SHA256-verified source snapshot. Validation against this excerpt establishes **local consistency only**; full independent ingestion and geometry validation remain blockers.

### Example — one full eligibility calculation

**Question `ib-cldr49-001`:** “According to Unicode CLDR 49, which of these places have SUNDAY as the default first day shown on a calendar?”

- Roster (16): `US CA MX BR JP KR IN SG GB FR DE GE CN AU NZ AE`.
- `criterion`: `weekData.firstDay == "sun"` in **CLDR JSON 49.0.0**, no fallbacks necessary for this roster.
- Answer (8): `US CA MX BR JP KR IN SG`.
- Other eight: `GB FR DE GE CN AU NZ AE` (all `mon` in the pinned table).
- **Scope:** default **calendar display** day for CLDR region data. This does not establish work schedules, religion, custom, or a legally imposed week beginning.
- **Not yet verified:** 16/16 Natural Earth geographic match and display coherence.
- Source: <https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json>, section `supplemental.weekData.firstDay`; interpretation: <https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data>.

## 4. Answer method by data category

| Source claim | Scoring unit | True criterion | False criterion | Uncertain / excluded |
|---|---|---|---|---|
| Locale default (initial pilot) | Versioned CLDR region | Exact value matches source key | Exact known value does not match | No applicable code, conflicted overrides, unmapped geography |
| Jurisdictional policy | Jurisdiction + as-of date | Law/official source explicitly in force | Official source establishes not in force | Federal/subnational split, disputed status, unclear enforcement |
| Surveyed language/culture (future only) | Documented sample area | Predeclared statistical threshold + adequate sample | Supported below threshold | No sample, nonrepresentative sampling, wide uncertainty |
| Physical/environmental value (future only) | Explicit measurable area + time | Reproducible threshold on specified raster/measurement | Measurement supports not meeting threshold | Resolution mismatch, missing data, projection/season ambiguity |
| IANA time zones (candidate only) | Named IANA locality + exact UTC instant, or audited polygon | Computed UTC offset meets rule | Computed offset does not | Representative locality treated as entire territory, stale time rules |

Do not change unit definitions just to make a visually convenient answer. `null`/unknown is not `false`.

## 5. Derived result and game separation

- `truthSet = set(answerTerritoryCodes)`. Only `eligibleTerritoryCodes` can be claimed.
- Presentation is allowed to render the world for context, but must **not** suggest the unscored world was surveyed.
- Scoring stays **exactly as approved in Stage 2**; Stage 3 adds no score changes. Result states use TP, FP, FN, TN and an ineligible state.
- Score and content correctness must come from the same canonical code IDs; an illustrated background cannot provide hit-test geography.
- No data-fetching or dynamic answer generation at runtime in the initial pilot.

## 6. Release gates

**Content-gate A** (current three samples): source URL and version pinned; exact values checked, semantic qualifier present, valid 16-unit roster with 3–9 positives; no unsupported countries silently scored. This is *content verification*, not full readiness.

**Production-gate A** (still closed): independently fetched version-pinned source SHA256 and attribution; complete country-code/geometry crosswalk; polygon and accessibility checks; second factual review; full citation/correction UI. All three proposed pilot records remain blocked until then.

There are only **three** content-verified rounds, not five. A real five-round Daily requires two more independently validated rounds and approval before publishing.
