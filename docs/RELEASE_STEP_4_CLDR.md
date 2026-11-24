# Release Readiness Step 4 — CLDR source provenance and editorial review

All 80 answer classifications in the fixed pilot were recomputed from Unicode CLDR 49 XML and cross-checked against the official CLDR 49 JSON. Each round has eight matches and eight non-matches. The prompts, candidates, answers and scored rules remain as approved. This is an implementation-side audit. A separate editor’s review and sign-off are pending.

## Pinned upstream sources

The [CLDR 49 release](https://cldr.unicode.org/index/downloads/cldr-49) is dated 2026-10-22. The `release-49` XML tag resolves to `96e54b273d2da4ec6fbad350ba19ff23fa24a588`; the CLDR JSON `49.0.0` tag resolves to `a4b67247b446fd51b475991017a2481911210c60`. Each tag URL returned the same bytes as its commit URL.

| Archived file | SHA-256 |
|---|---|
| `supplementalData.xml` | `745150ec1408d50e1a272b65654a5dd645f3e60f5cc2898b576f725b28538d1a` |
| `weekData.json` | `41f6cf7ae9b1123375f08a074e4a869406ea6b33a51ac51bd3d4b9f9581e1701` |

The raw files, both upstream notices, license digests and exact commit URLs are in `data/cldr/49/`. The data files are covered by Unicode License V3. The React app links each reveal to the pinned XML; the raw archives stay outside the web bundle.

## Recompute and review

```sh
python tools/audit_cldr49_source.py --output /tmp/pilot-classifications.tsv
diff -u docs/release-evidence/cldr/pilot-classifications.tsv /tmp/pilot-classifications.tsv
```

The script verifies the four archived byte digests, constructs each property table from the XML, and compares it to the full corresponding JSON property table. Answers come from primary territory keys or `001`, never from alternate values. The JSON key `GB-alt-variant` is Sunday while the scored base key `GB` is Monday. The defaults checked are `firstDay=mon`, `weekendStart=sat` and `minDays=1`. The TSV shows each candidate’s property, target, source key, value and match decision. The compiled pilot data is the fixture being compared.

## Editorial review record

Use the exact prompts in `public/data/geo/natural_earth_50m_pilot.json`, the reveal copy in `public/data/geo/stage11_reveal_copy.json`, and the 80-row TSV. The implementation-side review found the following wording and scope consistent with the source:

| Round | Wording and caveats checked | Classification |
|---|---|---|
| 001 | “First day shown on a calendar” refers to `firstDay`, a locale display convention. The GB alternate is outside the scored default. | 8 / 16 Sunday |
| 002 | Saturday as the first calendar display day is a locale convention. | 8 / 16 Saturday |
| 003 | Friday is the recorded default weekend start. India is Sunday and candidates without a regional value inherit Saturday. The reveal distinguishes software defaults from personal days off. | 8 / 16 Friday |
| 004 | Four days in the new year is a week-numbering threshold. Seven of the eight negative candidates inherit one day; the US sets one day explicitly. | 8 / 16 four days |
| 005 | The eight positive candidates inherit Saturday. The other candidates explicitly use Friday, Sunday or Thursday. The reveal distinguishes weekend start from calendar-week start. | 8 / 16 Saturday |

The second editor must independently review every row and the prompt, reveal, region scope and source links for each round. Record the reviewer’s name, date, and any disagreements or corrections before closing the editorial gate. No independent reviewer or sign-off has been recorded. Public release remains NO-GO.
