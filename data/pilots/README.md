# Stage 3 editorial fixture — not a deployable game dataset

- `three_pilot_questions.json`: three CLDR-49-based 16-territory rounds whose source-key values and fallbacks were manually checked against the tagged official raw file (2026-11-23).
- `cldr49_curated_source_excerpt.json`: limited, hand-transcribed source value excerpt; **not** a downloaded upstream archive.
- `tools/build_stage3_fixtures.py`: reproduces both files from pinned, manually read source entries.
- `tools/validate_stage3_content.py`: verifies internal consistency and approved round constraints, but **does not** fetch Unicode's official file or verify geographic polygons.

**Redistribution notice:** Source-derived data: © 2015–2024 Unicode, Inc. in the CLDR JSON repository's 49.0.0 LICENSE, subject to Unicode License Version 3, <https://github.com/unicode-org/cldr-json/blob/49.0.0/LICENSE>. The redistributed game data/documentation must carry the full applicable Unicode copyright and permission notice. The pilot is a limited derivative snapshot for internal design review only, not a replacement for the pinned original.

**Warning:** The map join, content review, full source ingest/SHA256, and two additional Daily questions are still required. The three verified content sets do not form a publishable five-round Daily.
