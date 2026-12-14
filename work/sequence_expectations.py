"""Independent fixture oracle; does not execute SPL or prove Splunk semantics."""
import csv
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

root=Path(__file__).resolve().parents[1]
groups=defaultdict(list)
with (root/'data/synthetic_windows_logons.csv').open(encoding='utf-8',newline='') as f:
    for row in csv.DictReader(f):
        if row['TargetUserName'] and row['IpAddress']:
            groups[(row['host'],row['TargetUserName'],row['IpAddress'])].append(row)
matches=[]
for key,events in groups.items():
    failures=[]
    for event in sorted(events,key=lambda r:(r['timestamp'],r['EventCode'])):
        if event['EventCode']=='4625':
            failures.append(event)
            continue
        success_time=datetime.fromisoformat(event['timestamp'])
        failures=[f for f in failures if 0<=(success_time-datetime.fromisoformat(f['timestamp'])).total_seconds()<=600]
        if len(failures)>=5:
            delta=(datetime.fromisoformat(event['timestamp'])-datetime.fromisoformat(failures[0]['timestamp'])).total_seconds()
            if 0<delta<=600 and failures[-1]['timestamp']<event['timestamp']:
                matches.append(dict(device=key[0],account=key[1],src_ip=key[2],failures=len(failures),success_utc=event['timestamp'],seconds=delta))
assert len(matches)==5, matches
assert not any(m['account']=='lab_order_test' for m in matches)
out={'method':'Independent Python oracle; compare against live SPL, not an SPL execution test','count':len(matches),'matches':matches}
(root/'data/expected_sequences.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2))
