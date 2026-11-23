#!/usr/bin/env python3
"""Offline integrity/self-inventory of the Stage 14 *handoff*, not a deployment gate.

This script never approves public release, uploads anything, or installs dependencies.
"""
from __future__ import annotations
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NEEDED = [
    'README.md', 'package.json', 'index.html',
    'src/app/App.tsx', 'src/game/engine.ts', 'src/game/daily.ts',
    'src/geography/GeoLab.tsx',
    'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html',
    'public/data/geo/stage11_five_rounds.json',
    'public/data/geo/stage9_lowres_preview.json',
    'docs/RELEASE_NOTES.md', 'docs/OPERATIONS.md',
    'docs/RELEASE_GATES.md', 'docs/HANDOFF_CHECKLIST.md',
    'docs/QA_REPORT.md', 'docs/CONTENT_AUDIT.md',
    'docs/release_gate_status.json',
]
missing = [p for p in NEEDED if not (ROOT / p).is_file()]
for p in NEEDED:
    if p in missing:
        print('MISSING', p)
    else:
        print('PRESENT', p)

rounds = json.loads((ROOT / 'public/data/geo/stage11_five_rounds.json').read_text())
status = json.loads((ROOT / 'docs/release_gate_status.json').read_text())
print('PUBLIC RELEASE:', status['publicRelease'])
print('DEPLOYMENT AUTHORIZED:', status['deploymentAuthorized'])
print('OPEN P0 GATES:', ', '.join(x['id'] for x in status['p0Gates'] if x['status'] != 'passed'))
print('LOCKFILE PRESENT:', (ROOT / 'package-lock.json').exists())
print('NODE_MODULES PRESENT:', (ROOT / 'node_modules').exists())
print('SOURCE FIXTURE FORMAT:', rounds.get('format', 'format unspecified'))

manifest = ROOT / 'docs/STAGE14_HANDOFF_HASHES.sha256'
if manifest.is_file():
    bad = []
    for line in manifest.read_text().splitlines():
        if not line.strip():
            continue
        expected, path = line.split('  ', 1)
        f = ROOT / path
        if not f.exists() or hashlib.sha256(f.read_bytes()).hexdigest() != expected:
            bad.append(path)
    print('SHA256 HANDOFF MANIFEST:', 'PASS' if not bad else 'FAIL: ' + ', '.join(bad))
else:
    print('SHA256 HANDOFF MANIFEST: not generated')

if missing or ('bad' in locals() and bad):
    raise SystemExit(1)
if status['publicRelease'] != 'NO_GO' or status['deploymentAuthorized'] is not False:
    print('WARNING: Ledger differs from Stage 14 approval scope; require fresh owner review.')
    raise SystemExit(2)
print('HANDOFF INTEGRITY: PASS')
print('PUBLIC DEPLOYMENT: NOT AUTHORIZED / NO-GO')
