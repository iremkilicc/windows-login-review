"""Fail CI on AppInspect failure/error or an unrecognized/empty report.
Manual checks and warnings are reported separately, not treated as approval.
"""
import json
import sys
from collections import Counter
from pathlib import Path
report=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
counts=Counter()
for app in report.get('reports',[]):
    for group in app.get('groups',[]):
        for check in group.get('checks',[]):
            counts[check['result']]+=1
if not counts:raise SystemExit('No check results found; report schema needs review.')
print(json.dumps(dict(counts),indent=2))
allowed={'success','failure','error','future_failure','warning','manual_check','skipped','not_applicable'}
if set(counts)-allowed:raise SystemExit('Unknown check result; report schema needs review.')
if counts['failure'] or counts['error'] or counts['future_failure']:raise SystemExit('AppInspect failures/errors require correction.')
print('No machine-reported failure/error. Manual checks and warnings still require human review.')
