# World Development Indicators playtest snapshot

The 50 entries in world-bank.json store the indicator ID, observation year, unrounded numeric values, unit and authored puzzle rule. The source is the World Bank Indicators API (World Development Indicators, source 2). Retrieve an entry from https://api.worldbank.org/v2/country/all/indicator/INDICATOR?source=2&date=YEAR&format=json&per_page=400 using its ID and year. Country keys use ISO alpha-2 with XK for Kosovo. Aggregates and missing observations are excluded. Missing data never means zero. The snapshot is shared by the timed naming game and the Claim & Lock edition. Indicator metadata and provider credits are linked in each reveal at https://data.worldbank.org/indicator/INDICATOR.

Rebuild both manifests with python tools/build_world_naming.py and python tools/build_daily_preview.py. Add --check for an offline reproducibility check. Freeze scores with the edition version when changing puzzle rules or source observations.
