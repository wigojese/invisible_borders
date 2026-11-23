# Invisible Borders — Stage 8 Review
## C1 Ink Riot · Running foundation and first shell

**State:** COMPLETE FOR OWNER DESIGN REVIEW, **NOT APPROVED**.
**Owner approval received:** `APPROVE STAGE 7` on 2026-11-23.
**Do not advance:** Stage 9 country geometry remains locked.

## 1. Scope delivered

The previously approved Stage 7 architecture has been scaffolded in the **existing repository root**:

- `package.json` declares React 19, Vite 8, strict TypeScript, Zod 4, Vitest, ESLint, Prettier and Playwright; `src/main.tsx` bootstraps the React app.
- `src/app/App.tsx` supplies typed hash navigation for Discover / Daily / Atlas / About and a controlled error-state demonstration. The user can navigate with real links and browser history/back.
- `src/app/ErrorBoundary.tsx` handles unforeseen React render exceptions with visible recovery rather than a white screen.
- Responsive C1 opening poster implemented using overprinted condensed type, custom vector imaginary continents, cobalt evidence plane, coral printing ink and original Stage 5 textures.
- Daily preview explicitly marked **MOCK CONTENT**, with fictional decorative geometry; no real source claim or score.
- Atlas is an honest empty state; About explains the work-in-progress nature.
- Semantic landmarks, skip link, keyboard-native links/buttons, `aria-current`, touch-safe CTA, focus indicators and reduced-motion styles included.
- Dependency-free standalone review build (`stage8_preview/index.html`) plus a one-file self-contained HTML preview is provided in parallel so the owner can inspect the actual visual shell without npm.

## 2. What was checked, what was not

| Verification | Result | Evidence / qualification |
|---|---|---|
| Standalone review browser check | **PASS: 91/91** | `design/stage8/previews/browser_checks.json`. Chromium through Playwright `page.set_content` of inlined preview assets |
| Width checks | **PASS: 320, 360, 390, 430, 768, 1000, 1440px** | No horizontal document overflow, CTA height >=48px, screens visible |
| Navigation & error state | **PASS for standalone review** | Home→Daily→Atlas→About→controlled error→recover at all seven sizes |
| Runtime JS errors in review | **None observed** | Browser `pageerror` listener in tested paths |
| TypeScript/TSX syntax transpilation | **PASS: 8 files, 0 syntax errors** | `tools/check_stage8_source.cjs`, global TypeScript compiler |
| Exact React 19 / Vite 8 install | **BLOCKED** | `registry.npmjs.org` cannot be resolved from this container |
| Production `tsc -b` / Vite build | **NOT VERIFIED** | Cannot fetch React/Vite types/dependencies or generate lockfile |
| Production React Playwright E2E | **NOT RUN** | Must install dependencies and start Vite first |
| Physical phone / screen reader | **NOT TESTED** | Separate Stage 13 acceptance work |
| Real geography / sourced rounds | **NOT IN SCOPE** | Stages 9 and 11 |

**Critical distinction:** The standalone preview shares visual styles and screen structure with the React source, but is separately generated; it is not a Vite production bundle and cannot prove build health. It is an owner-review fallback with full disclaimer.

## 3. Visual critique and gaps

- **What is working:** High-impact two-line Ink Riot display system, coral/cobalt/yellow contrast, original image-free cartographic poster illustration, tactile assets loaded separately from evidence, condensed editorial hierarchy, consistent dark-and-yellow CTAs. The initial screen has no generic card-based dashboard.
- **What requires refinement:** The placeholder continent illustration is more graphic than the rich hand-painted user reference set; poster lettering currently uses safe fallback fonts rather than a genuinely custom display face. Humanising brushwork, richer gouache edges and carefully authored lettering are future Stage 12 tasks.
- **Map caution:** The stylised world is categorically imaginary. Its proportions and invented shapes must not be treated as a candidate country map, map evidence or a selectable boundary; Stage 9 will build a separate accurate data renderer.
- **Readability:** Reading copy stays upright, near-black on coral/paper, and within a clean region. Any future print registration and texture must remain outside factual map paths, labels, and focus rings.
- **Responsive caution:** Layout passes basic width checks, but the 320px poster has compressed typography. It remains a candidate for revisiting during real-device tests and at 200% zoom.

## 4. Asset inventory

Original approved Stage 5 procedural files copied into `public/art/`: `paper_fibre.webp`, `coral_ink.webp`, `cobalt_gouache.webp`, `yellow_halftone.webp`. Approx. 0.6 MB combined. These are visual backing materials, not user-provided original reference images, and do not include any redistributed font files. The standalone all-in-one preview is ~0.56 MB including CSS/JS and inlined texture data.

## 5. Project exit status

Stage 8 core visual/UX preview exists and can be inspected, but **its planned npm install and production build could not be verified here**. This is a release/technical acceptance caveat, not a user-facing bug proven in source. Once dependencies are installable, run `npm install && npm run typecheck && npm run lint && npm run test && npm run build && npm run test:smoke`, fix actual findings, and commit the generated lockfile.

**Approval gate (one concrete question):** *Approve the 360px C1 opening poster and four-section shell layout as the Stage 8 design baseline, with npm build verification still outstanding?*

Stop. Stage 9 is locked until explicit owner approval.
