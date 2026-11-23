# Stage 5 — C1 Ink Riot design-system preview

This directory contains **static visual specimens**, not a working application and not a production geographic map. Open `INDEX.html` or any numbered HTML preview from a browser. The `previews/` PNGs are verified Chromium renderings, with 320/360/390px game screens.

## Review order

1. `01_HEADLINE_SYSTEMS.html` — four substantially different headline compositions.
2. `02_TEXTURE_SPECIMENS.html` — six material samples at phone scale.
3. `05_BACKGROUND_FAMILIES.html` — four atmosphere systems.
4. `03_FUNCTIONAL_UI_KIT.html` — map correctness/selection states and buttons.
5. `04_MOBILE_GAMEPLAY_360.html` — a compact test of the entire hierarchy.

This preview is intentionally not interactive. The countries are fictional schematic shapes, source values cannot be inferred from the illustrations, and any score is sample copy only. Art source is original CSS, SVG and deterministic procedural images; no font files or supplied user images included.

## Rebuild

`python3 tools/build_stage5_system.py && python3 tools/build_stage5_backgrounds.py && python3 tools/render_stage5_system.py && python3 tools/stage5_system_checks.py`

Details and tested limitations: `../../docs/DESIGN_SYSTEM.md`.
