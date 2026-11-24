# Release Readiness Step 6 — Device and accessibility QA

The compiled React preview was tested locally. The physical-device and assistive-technology gate remains **blocked**. No public deployment was made.

## Fixes verified in the build

- Lock and Skip now move focus to the answer reveal. Next moves focus to the new question or the completion panel. Inspect places opens and focuses the territory list, including the locked, scrollable review state.
- Skip to content now stays on the active hash route. The opening wordmark has an explicit image role and accessible name. Neither change alters the visual identity.
- If the checkpoint saves but the final Atlas write fails, the app reports a saving failure. The in-memory run can still complete and the checkpoint can still be restored.

## Tests and evidence

| Check | Environment and coverage | Result |
|---|---|---|
| Keyboard and focus | Chromium on Linux. Skip link, list expansion, Space to select, Enter to lock, inspect the locked list, and advance to the next heading. | Pass |
| Responsive reflow | Chromium at 640 and 320 CSS pixels, forced colors and reduced motion. Checked horizontal bounds, visible focus, selection, lock and advance. | Pass |
| Actual browser zoom | Headless Chromium, 1280-pixel window, Chrome Tabs zoom set to 200% and 400%. Checked document width and successful roster toggling at both settings. | Pass |
| Touch and small countries | Chromium Pixel 7 and iPhone 13 profiles. Singapore’s alternate roster button measured at least 44 CSS pixels high. Touch toggles the place and the zoom controls work. | Pass |
| WebKit smoke | Playwright Linux WebKit 27.2 with iPhone 13 viewport, touch and user-agent profile. Tap, lock and reload recovery on the compiled app. | Pass in emulation |
| Storage | Chromium. Denied storage, normal reload recovery, and a simulated quota failure affecting only the Atlas write. | Pass |
| Automated WCAG rules | axe-core 4.11.1 on Home, Daily choosing, Daily reveal, empty Atlas and About. Chromium and Linux WebKit. | No violations reported by the selected rules. Manual contrast review is still needed for flagged nodes. |
| Performance sample | Three cold localhost loads, Chromium Pixel 7 profile, 4× CPU throttling. Measured time until the Singapore roster control was available. | Recorded in `performance.log`; no physical-device or real-network measurement |

Evidence is under `docs/release-evidence/accessibility/`. The axe rules ran with WCAG 2 A/AA, 2.1 A/AA and 2.2 AA tags. The scanner flagged elements including texture backgrounds and graphical glyphs for manual contrast review. The full output keeps those selectors and reasons. No conformance claim follows from a clean automated scan.

Run `npm run release:verify-build` to reproduce the compiled browser suite. For the optional axe probe, obtain axe-core 4.11.1 in a scratch directory, build the app, and serve it with `npm run preview -- --host 127.0.0.1 --port 5186 --strictPort`. Run `node tools/qa_accessibility_probe.mjs /path/to/axe.min.js chromium` or use `webkit` in a Playwright environment with WebKit and its system libraries. The Linux WebKit host used local copies of the missing Debian libraries in the browser bundle. No system package installation or deployment was needed.

## Physical device and assistive-technology checks still open

| Target | Evidence to record | Status |
|---|---|---|
| Physical iPhone, Safari and VoiceOver | Device, iOS and Safari versions. Check swipe order, announcements for selection, lock summary and inspect list, touch targets, text enlargement, recovery after tab reopen and a cold load. | Pending |
| Physical Android, Chrome and TalkBack | Device, Android and Chrome versions. Check the same flow, touch exploration, system font size and storage recovery. | Pending |
| Desktop screen reader such as NVDA | OS, browser and reader versions. Verify announced region names, checked or pressed state, locked results and focus after Next. Inspect at 200% and 400% native browser zoom. | Pending |
| Manual contrast and physical performance | Check reported contrast nodes under rendered textures, high-contrast palettes and representative physical-device load times. | Pending |

Use the compiled preview locally for device checks, through a private same-network connection if needed. After the scheduled dates, open a dated past edition through the archive to test play and use the scheduled test dates on an isolated fixture for saved progress. Record expected and actual results plus any reproducible failure. Keep the release gate blocked until the missing checks and reviewer sign-off are recorded.
