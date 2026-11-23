# Invisible Borders — Owner & Developer Handoff Checklist

This is the **Stage 14 handoff checklist**, not a public launch checklist. No action here deploys the site.

## What to open first

- [ ] `INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html` — playable five-round demonstration with the most recent factual copy correction
- [ ] `docs/RELEASE_NOTES.md` — what is real versus provisional
- [ ] `docs/RELEASE_GATES.md` — P0 no-go matrix
- [ ] `docs/QA_REPORT.md` / `docs/CONTENT_AUDIT.md` — detailed evidence and limitations
- [ ] `01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md` and `docs/DESIGN_SYSTEM.md` — binding C1 design direction

## For the developer accepting the package

- [ ] Unzip into a fresh workspace, preserve the full folder hierarchy
- [ ] Check `docs/STAGE14_HANDOFF_HASHES.sha256` against the extracted paths
- [ ] Verify Node.js and npm versions on the development machine
- [ ] With network access, install dependencies and generate/commit the missing npm lockfile
- [ ] Use `npm ci`, then run **all** typed/build/lint/unit/E2E checks and save actual logs
- [ ] Run the preview locally and inspect phone widths as well as desktop
- [ ] Do **not** replace map or content data without pinned-source, licensing and independent editorial review
- [ ] Do **not** deploy; no platform permission has been granted

## Source-of-truth locations

| What | Where |
|---|---|
| Project rules | `02_INVISIBLE_BORDERS_STAGE_GATED_MASTER_PROMPT.md`, `docs/STAGE_PLAN.md` |
| Product and scoring rules | `docs/PRODUCT_BRIEF.md`, `docs/GAME_RULES.md`, `docs/SCORING_EXAMPLES.md` |
| Visual decisions | `docs/VISUAL_DIRECTION_REVIEW.md`, `docs/DESIGN_SYSTEM.md`, `design/system/` |
| Application source | `src/` |
| Question fixtures | `public/data/geo/stage11_five_rounds.json` |
| Reveal language | `public/data/geo/stage11_reveal_copy.json` |
| Legacy map (not for public release) | `public/data/geo/stage9_lowres_preview.json` |
| Original authored assets | `public/art/stage12_city_tram.svg`, `stage12_landscape.svg` and their WebPs |
| QA evidence | `design/stage13/`, `docs/QA_REPORT.md`, `docs/CONTENT_AUDIT.md` |
| Launch gating and procedures | `docs/RELEASE_GATES.md`, `docs/OPERATIONS.md` |
| Owner approvals | `docs/DECISION_LOG.md` |

## Next iteration order (evidence-driven, not speculative features)

1. **Unblock the production toolchain** with locked dependencies, source compilation and real E2E evidence.
2. **Replace provisional map** with official 1:50m and audit the 32-code roster and contested/overseas geography.
3. **Source-certify all five rounds**, then add genuinely varied independently reviewed questions and date-aware rotation.
4. **Fix answer reveal focus and testing on phones**, using real devices and assistive technology.
5. **Test zero-score feedback** with novice users before any formula change.
6. **Refine painted typography and scenes** without sacrificing accurate map interaction or label contrast.

**Current state:** Stage 14 prepared for owner approval; public deployment **NO-GO**.
