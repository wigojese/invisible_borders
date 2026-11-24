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
