# Release Readiness Step 2 — Natural Earth 1:50m integration

The React pilot uses Natural Earth Admin 0 Countries at 1:50m, release v5.1.1. The [upstream release](https://github.com/nvkelso/natural-earth-vector/tree/v5.1.1) resolves to commit `9380cca83db5f9aef52d5e762765100745f84b27`. The source is the [commit-pinned GeoJSON](https://raw.githubusercontent.com/nvkelso/natural-earth-vector/9380cca83db5f9aef52d5e762765100745f84b27/geojson/ne_50m_admin_0_countries.geojson). The tag and commit URLs returned identical bytes. Natural Earth distributes its map data in the [public domain](https://www.naturalearthdata.com/about/terms-of-use/).

The SHA-256 of the original, uncompressed bytes is `3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb`. Those bytes are archived losslessly in `data/geography/natural-earth-5.1.1/ne_50m_admin_0_countries.geojson.gz`.

## Reproduce

With Python 3.12, install the converter dependencies in an isolated environment and run:

```sh
python -m pip install pyproj==3.7.2 shapely==2.1.2
python scripts/prepare_natural_earth_50m.py --check
```

Omit `--check` to regenerate `public/data/geo/natural_earth_50m_pilot.json`. Conversion uses Equal Earth (EPSG:8857), the existing 900 × 452 frame, and fixed scale. All 242 Admin 0 records retain polygon parts and holes. The exporter applies no simplification and checks that rings fit the viewport without crossing the antimeridian unsplit or collapsing at three decimal places. SVG paths use even-odd fill. No source archives are served with the React app.

## Territory policy

- Feature IDs come from Natural Earth’s `ADM0_A3`. The candidates retain the existing 32 region codes and labels. The converter verifies each proposed match against `ISO_A2`, using `ISO_A2_EH` for France because its standard field is `-99`.
- Natural Earth Admin 0 Countries provides de facto context. The pilot displays the upstream country shapes and identifies their convention in the map notice. The layer includes disputed records as supplied, without adding separate claim lines or assigning recognition. Context shapes outside a round’s candidate set cannot be claimed.
- The country layer can aggregate overseas parts under one Admin 0 feature. Selecting any part of a candidate feature selects that candidate. Separately encoded territories retain separate IDs and do not inherit the parent’s gameplay state. France’s multipart shape is one example that needs review against the intended CLDR scope.
- Singapore, Bahrain and Qatar have polygons and supplemental selection markers anchored inside them. Bahrain and Qatar use offset markers with leader lines to separate their targets at world scale. The territory list remains available for every candidate.
- The five pilot rounds, candidate order, answer sets, and original handoff assets are preserved. The independent crosswalk audit, including the overseas and disputed-area display decisions, remains Step 3. Public release remains NO-GO.

[Step 3](RELEASE_STEP_3_CROSSWALK.md) records the subsequent audit and the resulting changes to selectable map units and disputed-boundary display.
