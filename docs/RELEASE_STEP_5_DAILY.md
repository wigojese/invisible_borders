# Release Readiness Step 5 — Daily rotation preview

The pre-release React app selects a five-round edition from an explicit calendar date on the device. The schedule ships with three local preview dates. Every edition uses the existing Claim & Lock rules and the same scoring function.

| Local date | Versioned edition | Content |
|---|---|---|
| 2026-11-24 | `cldr49-stage11-editorial-pilot-001` | Original five questions, byte-for-byte unchanged |
| 2026-11-25 | `ib-preview-2026-11-25-v1` | Regional clock format, paper size, euro tender, official French status, weekend end |
| 2026-11-26 | `ib-preview-2026-11-26-v1` | Regional clock format, two currency display-precision rules, official Arabic and official/de facto official English status |

The schedule contains 15 different prompts across the three editions. Each of the ten new rounds uses 12 of the 32 mapped territories and has three to nine qualifying places. The official [Unicode CLDR 49 XML](https://raw.githubusercontent.com/unicode-org/cldr/96e54b273d2da4ec6fbad350ba19ff23fa24a588/common/supplemental/supplementalData.xml) is the source for all ten new questions. The generator checks its archived checksum and uses the named territory-level fields. Currency questions use tender validity on the CLDR release date and standard display digits. Language questions use explicit status codes. These are questions about named datasets and defaults, with the source and caveat available in the reveal.

## Dates and saved progress

- The device’s local calendar day selects the edition. The client checks the date when it gains focus or visibility and every 15 seconds during play. There is no server clock.
- The schedule uses unique date and edition IDs and rejects duplicate question IDs and prompts. Dates outside the schedule show an empty state with past editions. The schedule never wraps or randomly chooses content.
- Each checkpoint is keyed by date and edition, and the existing checkpoint for the first edition is read as a fallback when it matches. The Atlas keeps existing plates and stores one plate per date and edition. Archived editions replay the original set as unsaved practice. Links for future dates are unavailable through the archive.
- Preserve every played date and its exact source, versioned question IDs and ordered round list. To correct a future unpublished edition, create a new revision and change the future date assignment before it goes live. For a played edition, record the correction in a new release note and use a new question version in a future edition. The old date retains its original snapshot and saved results. A changed edition ID isolates its checkpoint from the old revision.
- The finite preview intentionally expires on 27 November unless reviewed dates are added. A public calendar requires an independently reviewed question bank with broader source coverage and enough content for its intended launch period. The preview does not close the DAILY-ROTATION gate.

## Reproduce

```sh
python tools/build_daily_preview.py --check
python tools/audit_cldr49_source.py
npm run release:verify-build
```

`public/data/geo/daily_preview_v1.json` is generated from the pinned XML, question definitions and the preserved pilot IDs. Omit `--check` to regenerate after an approved content change. Independent editorial, geographic and real-device review remain pending. Public release is prohibited.

## Playtest revision — 24 November 2026

The 24 November revision introduced ten consecutive full-map editions from 24 November through 3 December 2026. Each date contains five different topics. All 32 mapped countries are playable in each new round. One optional hint per browser and local date marks half the nonmatches with a dashed outline in one round. Existing claims and the F0.7 calculation use the full playable map. Players use the neutral map with a pointer, touch, or keyboard. Every dated edition and each of its five puzzles is immediately accessible through the practice chooser. Practice does not write Daily checkpoints or Atlas scores.

The three original editions described above retain their round data, date-only archive links and Atlas records. The archive also offers a link to resume an original same-day checkpoint. The revised editions use separate IDs.

The 50 questions are defined in `tools/field_editions.py`. The generator checks the archived Countries database snapshot and CLDR source against their SHA-256 values. Each reveal identifies its source. Country classifications, border lists, names and statistics follow those snapshots. The Countries database is distributed under ODbL 1.0 with its license in `data/countries/LICENSE`. Independent factual and physical-device review remain open.

## Statistics playtest revision — 25 November 2026

The ten editions now ask five dated World Development Indicators questions apiece. Both geography games use the same 50 indicators. Timed naming accepts qualifying countries across its worldwide roster. Claim & Lock scores countries in its map roster with a reported observation for that round. Both modes compare the archived, unrounded values to the threshold in the prompt.

The statistical editions have their own checkpoints and daily averages. Previous completed scores remain in the Atlas. The original CLDR pilot editions remain in the archive. See [the snapshot notes](../data/statistics/README.md) for sources and regeneration commands.
