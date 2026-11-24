# Release Readiness Step 3 — Geographic crosswalk audit

The implementation audit linked all 32 distinct pilot region codes to the rendered Natural Earth features across 80 candidate slots. The converter compares each candidate Admin 0 geometry against the union of its source map units and records the selectable feature and applicable rounds in the generated crosswalk TSV. It fails if the union changes or an unhandled map unit has a different region code. The existing five rounds and all scoring inputs are copied unchanged.

## Candidate and context decisions

| Region or area | Decision |
|---|---|
| France (`FR`) | Only map unit `FXX` (metropolitan France, including Corsica) claims France. French Guiana, Guadeloupe, Martinique, Mayotte, and Réunion have separate extended ISO region codes. Those five shapes remain visible as context and carry no France claim or reveal state. Consequently the UI keeps the approved roster label “France” but limits its selectable area to the corresponding map unit. |
| New Zealand (`NZ`) | Only map unit `NZL` claims New Zealand. Tokelau (`TKL`, region `TK`) is visible context. Cook Islands and Niue already have separate country features and remain context. |
| United Kingdom (`GB`) | England, Wales, Scotland, and Northern Ireland all carry extended code `GB`. The existing combined feature is retained. Crown Dependencies and overseas territories have their own country features and remain context. |
| Georgia (`GE`) | Admin 0 `GEO` and map unit `GEG` are spatially equal in this release. The selectable area follows that pinned upstream geometry; the source’s Abkhazia and South Ossetia lines are shown as disputed. |
| Israel and Palestine | The pilot’s `IL` joins only to upstream `ISR`; `PSX` with ISO region `PS` remains context. The source’s Golan Heights claim line is shown as disputed. |
| United States, Australia, China, and other candidates | Separately encoded units such as Puerto Rico, Australian Indian Ocean Territories, Hong Kong and Macao remain context. No candidate inherits features through sovereignty codes, a shared display name or a disputed-line identifier. The TSV gives the 32 exact joins. |
| Singapore, Bahrain, and Qatar | Keep the verified candidate polygons and supplemental markers. Bahrain and Qatar keep separate leader lines, and all three retain equivalent selection through the territory list. |

The map displays all 34 lines in the source’s disputed-boundaries layer as an inert dashed overlay, with a legend before and after locking. Their paths do not capture pointer events or change the selectable area. The display is tied to the v5.1.1 historical snapshot. It does not represent a current boundary survey or a position on sovereignty. An independent geographic reviewer should check the disputed-area treatment and the interpretation of territorial scope before gate closure.

## Source and reproduction

The supplemental [Admin 0 Map Units](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_map_units.geojson) and [Disputed Areas Boundary Lines](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_boundary_lines_disputed_areas.geojson) come from the same pinned v5.1.1 commit documented in Step 2 and share its public-domain terms. The original bytes are archived in `data/geography/natural-earth-5.1.1/`.

| Supplemental source | SHA-256 of uncompressed bytes |
|---|---|
| Admin 0 Map Units | `b8d421aca6e9e08e8cdf09cc26af111cc3e0deba4fe915611d58ade71e8a4db0` |
| Disputed Areas Boundary Lines | `1c4493dd213af9f02234f7385969b3b49a1095d6bbe80d90776af91ad442f396` |

With the Python dependencies from Step 2, run:

```sh
python scripts/prepare_natural_earth_50m.py --check --audit-output /tmp/candidate-crosswalk.tsv
```

Independent sign-off is still pending. The CLDR raw-source provenance and editorial review remain separate release work. Public release remains NO-GO.
