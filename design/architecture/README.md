# Stage 7 architecture decision evidence

This folder holds a standalone **synthetic SVG hit-test / art-layer isolation probe** plus two real Chromium screenshots and a JSON test log. It is not the Stage 6 gameplay prototype, a new production application, a D3/maplibre comparison benchmark, or geographic data.

## Reproduce

From project root:

```bash
python3 tools/build_stage7_architecture_spike.py
python3 tools/stage7_architecture_checks.py
```

Expect `PASS 48 synthetic SVG checks across 6 viewport sizes`. Tests use Python Playwright and installed `/usr/bin/chromium`, loading the probe with `page.set_content()` because direct file/localhost navigation may be blocked in the environment.

Test screens: 320, 360, 390, 430, 768, 1000 CSS pixels. Checks include list/map ID parity, SVG hit-testing through art overlay, SELECT/MOVE separation, zoom preservation, no page errors and no document horizontal overflow.

## Known limits

The 16 shapes are deliberately invented and have no relationship to countries or map projections. The artwork layer is a simple synthetic gradient used to test pointer-event isolation, not the finished C1 visual style. Browser check results do not validate real country geometry, true mobile hardware, data payload sizes, screen reader behavior or relative rendering performance versus MapLibre.
