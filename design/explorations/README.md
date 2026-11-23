# Stage 4 Design Explorations

**The nine HTML files are static compositions, not playable prototypes.** Each is 390×844 fixed-size and may be opened in a browser, although some browsers block `file://` iframe loading in the comparison gallery; native PNG previews are supplied as the most reliable option.

## Quick viewing

- **Side by side:** `C1_Ink_Riot__triptych.png`, `C2_Printed_Instrument__triptych.png`, `C3_Night_Poster__triptych.png`
- **High-resolution 1× reading:** any `__gameplay.png` / `__reveal.png`, and `__native_map_crop.png`
- **Browser gallery:** `STAGE4_COMPARE.html` with iframes referring to the other HTML files.

## Important disclaimer

Geographic shapes, selected pins, answer-map overlays and the displayed `802/1000` are illustrative art-only elements. They DO NOT come from the Stage 3 source-backed CLDR pilot or a Natural Earth polygon join. Do not ship them as a real answer map. The content question is sourced to Unicode CLDR 49's default first calendar-display day, which is not a statement of legal working-week practice.

## Reproducibility

`python3 ../../tools/build_stage4_visual_explorations.py`

`python3 ../../tools/render_stage4_comps.py`

Both must run from any working directory; paths are calculated relative to the scripts. Uses Pillow and Python Playwright with system Chromium. No custom font binaries distributed.
