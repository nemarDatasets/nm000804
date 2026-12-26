"""Run fnirs_bids.convert with an external OSF release directory."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Enumerate the two NIRx streams directly from the pinned OSF file.
from pathlib import Path
import hashlib
from zipfile import ZipFile
archive = Path('Data/rawData/rawData.zip')
source = Path(src) / archive
with source.open('rb') as handle:
    digest = hashlib.file_digest(handle, 'sha256').hexdigest()
if digest != '46edb4a676c37c119469d71e7558990f85b283493880877514c298caed7c71f4':
    raise ValueError('Expected rawData.zip file version 1 from OSF wspz4')
with ZipFile(source) as raw:
    meas = {'recordings': [{'path': f'{archive}!{name}', 'format': 'nirx'}
                           for name in raw.namelist() if name.lower().endswith('.wl1')]}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
