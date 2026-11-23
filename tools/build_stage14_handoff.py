#!/usr/bin/env python3
"""Assemble the Stage 14 OFFLINE SOURCE HANDOFF; do not deploy or infer readiness."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile, ZIP_DEFLATED
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / 'INVISIBLE_BORDERS_STAGE_14_HANDOFF.zip'
MANIFEST = ROOT / 'docs/STAGE14_HANDOFF_HASHES.sha256'
CORE = [
    'README.md', 'package.json', 'index.html',
    '01_INVISIBLE_BORDERS_DIRECTION_C_VISUAL_BIBLE.md',
    '02_INVISIBLE_BORDERS_STAGE_GATED_MASTER_PROMPT.md',
    'INVISIBLE_BORDERS_STAGE_12_OFFLINE_PLAYABLE.html',
    'src/app/App.tsx', 'src/game/engine.ts', 'src/game/daily.ts', 'src/geography/GeoLab.tsx',
    'public/data/geo/stage11_five_rounds.json',
    'public/data/geo/stage11_reveal_copy.json',
    'public/data/geo/stage9_lowres_preview.json',
    'public/art/stage12_city_tram.svg', 'public/art/stage12_landscape.svg',
    'docs/RELEASE_NOTES.md', 'docs/OPERATIONS.md', 'docs/RELEASE_GATES.md',
    'docs/HANDOFF_CHECKLIST.md', 'docs/STAGE14_REVIEW.md',
    'docs/release_gate_status.json', 'docs/QA_REPORT.md', 'docs/CONTENT_AUDIT.md',
    'docs/PROJECT_STATE.md', 'docs/DECISION_LOG.md', 'docs/NEXT_SESSION.md',
    'tools/stage14_handoff_verify.py', 'tools/build_stage14_handoff.py',
    'design/stage13/browser_qa_results.json',
]
for rel in CORE:
    if not (ROOT / rel).is_file():
        raise RuntimeError('Missing required handoff file: ' + rel)
MANIFEST.write_text(''.join(sha256((ROOT / path).read_bytes()).hexdigest() + '  ' + path + '\n' for path in CORE))

EXCLUDE_PARTS = {'.git', 'node_modules', '__pycache__', 'dist', 'coverage', 'test-results', 'playwright-report', '.venv'}
def allowed(path):
    rel = path.relative_to(ROOT)
    if any(p in EXCLUDE_PARTS for p in rel.parts):
        return False
    if path.name.endswith('.tsbuildinfo'):
        return False
    if path.name.startswith('.env') and path.name != '.env.example':
        return False
    if path.suffix in {'.pyc'}:
        return False
    return True
paths = sorted(p for p in ROOT.rglob('*') if p.is_file() and allowed(p))
with ZipFile(OUT, 'w', compression=ZIP_DEFLATED, compresslevel=7, allowZip64=True) as z:
    for p in paths:
        # preserve paths under a single project folder
        z.write(p, arcname='invisible_borders/' + p.relative_to(ROOT).as_posix())
with ZipFile(OUT) as z:
    bad = z.testzip()
    if bad:
        raise RuntimeError('Bad ZIP member: ' + bad)
    members = [m.filename for m in z.infolist() if not m.is_dir()]
    assert len(members) == len(paths)
    assert all(('node_modules/' not in x and '/.env' not in x) for x in members)
print('PACKAGE:', OUT)
print('FILES:', len(paths))
print('ZIP_BYTES:', OUT.stat().st_size)
print('ZIP_SHA256:', sha256(OUT.read_bytes()).hexdigest())
print('ZIP_INTEGRITY: PASS')
print('PUBLIC_RELEASE: NO_GO; DEPLOYMENT_NOT_AUTHORIZED')
