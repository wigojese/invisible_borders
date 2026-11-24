# Invisible Borders — Step 7 final audit

**Public release decision: NO-GO.** The November 24, 2026 audit covers the production React/Vite build of frozen revision `c767838c8f33f95917422f556c223a08dd726e27`. The standalone HTML previews are historical handoff material. [Download the pinned source](https://github.com/wigojese/invisible_borders/archive/c767838c8f33f95917422f556c223a08dd726e27.zip).

## Candidate integrity

At the start of the audit, GitHub `main` pointed to the frozen candidate. I ran the full production verifier in a fresh detached checkout with Node 24.22.3 and npm 11.19.1. A second clean install and build in a separate source directory produced identical SHA-256 digests for all 19 compiled files. I normalized tar file order, timestamps and ownership, then compared the two gzip archives byte for byte.

- Lockfile SHA-256: `b562e4ee6f0567c14851519c12eaba3c697a5afd16d147d6f2bd88f334170bf2`
- Local preview archive: `invisible-borders-c767838-preview.tar.gz`
- Normalized preview archive SHA-256: `3ba3c44f878b8ccfe52f2c4be0ddb7b7bcea175a2f6eff81ebceef97b29a1aa5`
- [Per-file checksums](release-evidence/final-audit/c767838/dist.sha256) and [full audit evidence](release-evidence/final-audit/c767838/)

To reconstruct the local preview archive from the pinned source, use GNU tar and the recorded Node and npm versions:

```sh
npm ci --no-audit --no-fund
npm run build
tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner --format=ustar \
  -cf - -C dist . | gzip -n > invisible-borders-c767838-preview.tar.gz
sha256sum invisible-borders-c767838-preview.tar.gz
```

## Checks rerun on the frozen candidate

| Check | Result |
|---|---|
| `npm run release:verify-build` | Clean install, TypeScript, ESLint, Vitest, Vite build, Chromium installation and tests against compiled Vite preview, dependency tree and npm audit passed. |
| Vitest and Chromium | 7 unit tests and 11 browser tests passed. Browser coverage includes five-round play, date changes, recovery after reload, archive isolation, map behavior, keyboard focus and storage failure handling. |
| Dependency checks | npm reported zero vulnerabilities. The lockfile matches the Step 1 inventory, which contains licenses for all 243 entries, including four MIT runtime packages. ESLint 9.39.5 still emits an unsupported-version notice. |
| Natural Earth replay | The pinned source regenerated 248 rendered features. All 32 region joins and the 80 original candidate slots matched the recorded crosswalk. |
| CLDR replay and Daily manifest | All four archived digests verified. The XML and JSON tables agreed, all 80 original classifications matched, and the three-edition preview reproduced byte for byte. |
| Browser accessibility probes | Chromium passed native 200% and 400% browser zoom. Linux WebKit with an iPhone 13 profile passed tap, lock and reload. axe-core 4.11.1 reported zero violations in the selected rules across the five sampled views in each engine, and flagged contrast items for manual review. |
| Persistence and performance | 25 simulated storage checks passed. Cold localhost timings were recorded for three Chromium runs using an emulated Pixel 7 profile and 4× CPU throttling. Real-device and actual network performance remain unmeasured. |

## Release gate decisions

| Gate | Decision | Evidence and remaining requirement |
|---|---|---|
| GEO-50M | Blocked | Pinned Natural Earth data and deterministic output verified. An independent geographic reviewer still needs to sign off the crosswalk and disputed/overseas display decisions. [Step 3](RELEASE_STEP_3_CROSSWALK.md) |
| BUILD | Blocked | Reproducible production build and compiled test suite passed. A second code reviewer still needs to review the frozen source, bundle and dependency evidence. [Build logs](release-evidence/final-audit/c767838/) |
| CLDR-PROVENANCE | Blocked | Data, licenses, hashes, defaults and alternate handling are recorded. An independent content/data reviewer still needs to replay and sign the extraction. [Step 4](RELEASE_STEP_4_CLDR.md) |
| EDITORIAL | Blocked | An independent editor still needs to record wording, classifications, caveats, citations and any corrections for the five original questions, plus editorial review of new Daily content before it can be included in a launch calendar. [Per-candidate evidence](release-evidence/cldr/pilot-classifications.tsv) |
| DEVICE-A11Y | Blocked | Physical iPhone/Safari/VoiceOver and Android/Chrome/TalkBack checks, desktop screen-reader coverage, manual contrast and representative device performance remain open. [Step 6](RELEASE_STEP_6_DEVICE_A11Y.md) |
| DAILY-ROTATION | Blocked | Three local editions cover November 24–26, after which the app offers archive play. A launch schedule needs a broader, independently reviewed question bank and enough unique dated editions for the intended launch period. [Step 5](RELEASE_STEP_5_DAILY.md) |
| OWNER-PUBLISH | Not granted | The owner authorized this audit only. Platform, domain, date, final artifact hash and deployment step remain unspecified and require a separate decision after the other gates close. No deployment was performed. |

## Candidate findings for the next review

The frozen candidate exposes a development-only **Preview error state** button and Stage 11 labels. It also copies the legacy geographic JSON and a JavaScript source map into the compiled output. Review and remove obsolete public assets and developer controls before a public candidate is built. The preview archive is for local review and there is no production rollback target.

Keep the frozen hash with the evidence. Attach the independent and physical-device results before changing gate status. If application files change, freeze a new revision and rerun the checks before asking for any separate publication decision.
