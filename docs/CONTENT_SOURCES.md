# Stage 3 — Source manifest, licences and verification status

**Research date:** 2026-11-23. **Status:** Stage 3 proposal for owner approval. Every recorded release/date below was checked against a primary source; no binary answer list is taken from secondary trivia websites.

## A. Version-pinned pilot answer source — Unicode CLDR 49

- **Project:** Unicode CLDR (Common Locale Data & Rules). **Release:** 49, dated **2026-10-22**.
- **Exact JSON data:** <https://raw.githubusercontent.com/unicode-org/cldr-json/49.0.0/cldr-json/cldr-core/supplemental/weekData.json>
- **Repository at immutable release tag:** <https://github.com/unicode-org/cldr-json/blob/49.0.0/cldr-json/cldr-core/supplemental/weekData.json>
- **Release note:** <https://cldr.unicode.org/downloads/cldr-49>
- **Normative interpretation:** <https://www.unicode.org/reports/tr35/tr35-dates.html#Week_Data>
- **Package licence:** [Unicode License v3](https://github.com/unicode-org/cldr-json/blob/49.0.0/LICENSE), SPDX `Unicode-3.0`, permits redistribution with required notice. For redistribution include the licence/copyright notice in associated documentation or with data; confirm correct upstream notice in the production dependency bundle.
- **Accessed:** 2026-11-23. **Observed embedded version:** `_cldrVersion: "49"`.
- **Data fields actually used:** `supplemental.weekData.firstDay` (raw lines ~58–209), `weekendStart` (~211–230) and fallback `001` (`sat`).
- **Method:** manually transcribed a small set of entries from the actual pinned raw source, plus verified the **complete `weekendStart` object** to check fallback absence. These values are explicitly disclosed in the pilot fixture. No source archive was downloaded to the workspace (network egress blocked), so **no legitimate official-file SHA256 can be given**.
- **Semantics:** `firstDay` is the first day shown in a **calendar view**, *not* necessarily the first work day or legal beginning of the week. `weekendStart` is an established locale default, not a census. `firstDay` may be overridden by locale keywords. `GB-alt-variant` is not the `GB` default and is therefore **not** a scored territory.
- **Risk:** only one source across three pilot rounds; repeated semantics risk reduced variety. Cross-version updates may differ. Players must see the source-restricted interpretation.
- **Current judgement:** **A** for three manually source-verified *content rosters*; **NOT production approved** until automated official source ingestion, digest and geometry QA.

## B. Proposed base-map geometry — Natural Earth

- **Collection:** Natural Earth, **1:50m Admin 0 Countries**, listed version **5.1.1**.
- **Dataset page:** <https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-0-countries-2/>
- **Licence:** public-domain raster and vector data. <https://www.naturalearthdata.com/about/terms-of-use/>. Attribution is optional but preferred: “Made with Natural Earth.”
- **Disputed-boundary policy:** <https://www.naturalearthdata.com/about/disputed-boundaries-policy/>. Natural Earth normally displays **de facto** boundaries and separately identifies disputed claims. Its country boundaries cannot be treated as the world's only political perspective.
- **Accessed:** 2026-11-23. **Status:** source page and terms verified; **geometry file not fetched, converted, or matched to CLDR codes**.
- **Critical constraint:** Natural Earth's “countries” layer is **not necessarily equivalent** to CLDR territory codes, especially overseas areas. No automatic `ISO_A2` one-to-one join is authorised. A reviewed crosswalk and treatment of small islands must be completed later. If the default countries layer is insufficient, switch to an appropriate map-units layer only with explicit review.

## C. Candidate for later questions — IANA time-zone database

- **Publisher:** IANA Time Zone Database.
- **Release listing:** <https://www.iana.org/time-zones/releases>, latest checked **2026f**, dated **2026-10-27**.
- **Distribution:** <https://data.iana.org/time-zones/releases/> (exact archive requires separate ingestion)
- **Legal:** Public-domain status for much of tzdb and file-specific notices require confirmation in the chosen archive and redistribution context; **not yet licensing-cleared** for content fixture.
- **Status:** B / **no verified country answer list**, no geometry or representative-city coverage audit. A query involving half-hour/quarter-hour offsets requires an exact UTC instant, a frozen tzdb version and carefully identified localities; `zone1970.tab` alone is not a polygon map of all applicable civil times.

## D. Context and future datasets — not approved for MVP answers

- `Unicode CLDR weekData`: approved *proposed* core research source only when Stage 3 owner approves.
- `Natural Earth 5.1.1`: proposed geometry layer; needs later dataset integration and exact feature inspection.
- `IANA tzdb 2026f`: candidate only; blocked for pilot content.
- New cultures, language surveys, road rules and climate sources require a fresh source-by-source review; examples from prior stage docs are **not evidence**.

## E. Suggested provenance fields per record

Source `publisher`, `title`, `canonical URL`, `specific file URL`, `version/tag`, `releaseDate`, `accessedDate`, `license`, `query/method`, `source unit`, `answer keys`, `inherited defaults`, `uncertainty`, `known disputes`, `editorialReviewer`, `geographyReviewer`, `integrityHash` (nullable until actually downloaded), `lastAudit`, `correctionLog`.

**Policy:** the on-screen reveal must name the source version and the precisely scored roster; **do not** color the rest of the world as fact when no validated global layer is available.
