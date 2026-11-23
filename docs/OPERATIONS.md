# Invisible Borders — Operations and Reproduction Guide

**For:** the project owner, a Windows/VS Code contributor, and a future reviewer.  
**Project status:** offline research prototype available; React production release **NOT VERIFIED**; no deployment authorized.  
**Last owner instruction:** Stage 14 handoff preparation only; do not deploy until every P0 gate is independently verified and the owner expressly approves the final artifact.

## A. Quickest way to inspect what exists (no npm required)

**Windows PowerShell:**

```powershell
# Extract INVISIBLE_BORDERS_STAGE_14_HANDOFF.zip into a folder, then:
cd .\invisible_borders
start .\INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html
```

This opens a self-contained **offline HTML prototype**. It includes five fixed research rounds, C1 artwork, a country list, and local progress. Some browser policies limit storage on `file://` pages; for more realistic local-origin behaviour run:

```powershell
python -m http.server 8808 --directory .
# Open http://localhost:8808/INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html
```

Or on a Mac/Linux machine, use `python3 -m http.server 8808` from the project folder. The server stays on **localhost** and is for development, not deployment. Do not interpret a working HTML file as a verified React production bundle.

## B. React application: clean setup on a connected computer

Required: Node.js with a recent compatible LTS version (Node 22.16+ recommended here), npm, Python 3 for optional data checks, and a Chromium-capable environment for Playwright. Install no external cloud services to run the basic local project.

```powershell
cd .\invisible_borders
node --version
npm --version
npm install              # FIRST connected setup ONLY: lockfile does not exist in the handoff
# Inspect npm install warnings, peer resolution, and lockfile changes; commit package-lock.json
npm ci                   # REPRODUCIBLE later clean installs after lockfile is committed
npm run typecheck
npm run lint
npm test
npx playwright install chromium
npm run test:smoke
npm run build
npm run preview
```

**As of the handoff:** none of the npm install / clean build / compiled E2E results above is claimed as passing. In the current workspace, dependencies were unavailable; the Stage 13 attempted build failed on missing `react`, `react-dom` and JSX typings. If a connected fresh build fails for another reason, fix and document it before seeking release approval. Never fabricate a successful build log.

For development instead of production preview, use `npm run dev`; Vite prints the local address. `src/main.tsx` is the entry point. `index.html` is the Vite shell; double-clicking **that** file is not a substitute for running Vite.

### Supported npm scripts already declared in package.json

| Script | Intended function |
|---|---|
| `npm run dev` | Vite dev server |
| `npm run typecheck` | TypeScript project check |
| `npm run lint` | ESLint |
| `npm test` | Vitest suite |
| `npm run test:smoke` | Playwright browser smoke checks |
| `npm run build` | TypeScript + Vite build into `dist/` |
| `npm run preview` | Local preview of compiled `dist/` |
| `npm run geo:check` | **Legacy Stage 9 crosswalk structural checks only** |
| `npm run test:stage10-engine` | Pure scoring-state check |
| `npm run test:stage11-persistence` | Simulated local persistence check |

No deployment script is provided: this is intentional.

## C. Editing the game carefully

### Change the question copy or candidates

- Main round fixture: `public/data/geo/stage11_five_rounds.json`.
- Reveal text and explanatory caveats: `public/data/geo/stage11_reveal_copy.json`.
- Editorial and provenance manifest: `data/pilots/stage11_five_round_editorial_manifest.json`.
- State/game logic: `src/game/daily.ts`, `src/game/engine.ts`.
- UI: `src/geography/GeoLab.tsx`, `src/geography/stage11Daily.css`.

Never change only one copy of a fact or hardcode the answer in a view. These JSON files are **pre-release fixtures**, not certified public data. After changes, update citations and source metadata, independently check all eligible choices, rerun content checks and compiled/browser tests. The current *self-contained* HTML snapshot is generated separately by `tools/build_stage11_preview.py` and/or stage-specific preview scripts; changing React source alone will not magically update that packaged snapshot. Check the builder's current behaviour and rerun its tests before sharing a new offline preview.

### Change C1 colour, typography or image texture

- Design rules: `docs/DESIGN_SYSTEM.md` and `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md`.
- Tokens: `src/styles/tokens.css` and `design/system/tokens.css` / `tokens.json`.
- UI treatments: `src/styles/main.css`, `src/styles/stage12.css`, `src/geography/geoLab.css`.
- Decorative SVG masters: `public/art/stage12_city_tram.svg`, `public/art/stage12_landscape.svg`; compressed display copies sit alongside them.

Do not paint over the actual map hit-test geometry. Keep map labels and controls high contrast, maintain keyboard focus, test forced-colours and reduced-motion modes, and capture 320/360/390/430px examples after UI changes. No third-party font files are included or authorized for redistribution.

### Geographic data — production conversion is still missing

- Current demonstrator JSON: `public/data/geo/stage9_lowres_preview.json`.
- Its builder `scripts/prepare_stage9_geometry.py` relies on a **local pyogrio test fixture** at an absolute path in the former build workspace, and is explicitly preview-only. It does NOT fetch/produce the required Natural Earth 1:50m v5.1.1 source.
- Source policy and schema: `docs/DATA_MODEL.md`, `docs/CONTENT_AUDIT.md`, `docs/TECHNICAL_ARCHITECTURE.md`.

Before replacing the map, fetch official version-pinned 1:50m polygon data with the relevant terms and metadata, save SHA256 of the actual original download, document projection and simplification, distinguish country from map-unit/territorial codes, and independently check overseas holdings/disputed regions. Build exact paths, list/mouse/keyboard equivalent targets, and assess small places like Singapore and Bahrain. No release if the 1:50m conversion or policy review is missing, even if a coarser map looks plausible.

### Original CLDR data

The intended release is Unicode **CLDR 49** and `weekData` fields, including default `001` inheritance. The pilot question counts were compared manually with the published data (80/80), **not** independently source-authenticated. Acquire pinned raw XML/JSON, archive license/version and raw SHA256, implement/review extraction separately, and obtain a second editor's dated sign-off. The game's language must say *recorded locale default*, not universal cultural habit, law or individual work schedule. See `docs/CONTENT_AUDIT.md`.

## D. Test and evidence protocol

1. Create an evidence folder per candidate or test session, with date, source revision and device/browser versions.
2. Record actual command outputs, not only green summary numbers.
3. Test normal, skipped, perfect, partial, select-all, missing/corrupted-storage and lock-immutable paths.
4. Check source provenance, actual 1:50m joins, factual caveats, keyboard navigation, focus after result, touch targets, zoom, screen readers, low-motion and forced colours.
5. Cross-check the **compiled** app, not just the older offline HTML.
6. Update `docs/RELEASE_GATES.md` and preserve signed evidence; only the owner can grant platform-specific launch approval.

To check the handoff without npm, run:

```powershell
python tools/stage14_handoff_verify.py
```

This checks files and reports **handoff integrity**, but it deliberately exits with a warning for the blocked **public-release** state. It does **not** validate the actual production build or accept a release.

## E. Deployment procedure (conditional; DO NOT RUN YET)

No host, domain, account, credentials, spending or deploy target has been approved. There is no automatic CI/CD deployment configuration in this handoff.

**Only after all P0 evidence is signed AND the owner explicitly approves the target and release hash:**

1. Confirm the selected platform's current deployment instructions and base path.
2. Record tested commit ID, `package-lock.json` hash, approved assets, source digests, and the `dist/` build SHA256 manifest.
3. Record the platform-specific environment variables (none required for the basic static prototype, but actual deployment configuration is still TBD). Never put secrets in git or this package.
4. Deploy the **built `dist/` output** from the audited commit to a private preview first; test origin, accessibility, asset paths, storage, and result persistence.
5. Have the owner separately authorize a public release after reviewing the preview.
6. Record target URL, timestamp, artifact hash, and verifier; monitor errors and source corrections.

**Rollback:** preserve the prior verified `dist/` artifact or deployment ID. If the new release fails, use the chosen platform's rollback/redeploy mechanism to restore that *previous tested artifact*, then check the live origin again. Reverting source alone does not restore the live deployment until it has been rebuilt/redeployed. Since no platform is selected, specific CLI commands are intentionally **not** invented.

## F. Known limitations and ownership

- Stage 13: public-release **NO-GO** due to geography, build, provenance, independent editorial review, device QA and daily content rotation.
- Browser demo: genuine offline five-round play, but not production certification, and not a daily-rotating service.
- Local progress: browser-local only, not synchronized or backed up; clearing site data loses it.
- Scoring: exactly the approved baseline-adjusted F₀.₇ rule; fairness issue is documented and requires player testing.
- Background art: stylised original SVG/WebP assets; richer painterly refinement is a follow-on design task, not a license to obscure the map.

**Owner question at handoff:** approve this *handoff documentation and offline pilot*, while **explicitly keeping public deployment forbidden** until the separate blockers and later release authorization are satisfied.
