"""Produce deterministic synthetic authentication records; never touches live logs."""
import csv
import json
import random
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

base = datetime(2026, 12, 7, 9, tzinfo=timezone.utc)
rows = []

def add(seconds, code, user, ip, kind, scenario, host='LAB-WIN01'):
    rows.append(dict(timestamp=(base + timedelta(seconds=seconds)).strftime('%Y-%m-%dT%H:%M:%SZ'),
                     EventCode=code, TargetUserName=user, IpAddress=ip,
                     LogonType=kind, host=host, scenario=scenario))

add(0,4625,'lab_ayse','192.0.2.10',2,'normal_typo')
add(30,4625,'lab_ayse','192.0.2.10',2,'normal_typo')
add(60,4624,'lab_ayse','192.0.2.10',2,'normal_typo')
for i in range(10):
    add(600+i*10,4625,'lab_deniz','198.51.100.20',3,'concentrated_failures')
add(720,4624,'lab_deniz','198.51.100.20',3,'concentrated_failures')
for i,user in enumerate(['lab_elif','lab_can','lab_ece']):
    add(1200+i*30,4625,user,'203.0.113.30',3,'multiple_accounts')
for i in range(2):
    add(1800+i*60,4625,'svc_lab_backup','192.0.2.40',5,'service_failures')
add(2400,4624,'lab_mert','192.0.2.50',10,'ordinary_success')
add(2500,4624,'lab_selin','192.0.2.60',2,'ordinary_success')
add(2700,4625,'lab_unknown','',3,'missing_source')
assert len(rows)==22
assert sum(r['EventCode']==4625 for r in rows)==18
root=Path(__file__).resolve().parents[1]
# Keep the original 22-event beginner fixture separately.
small=root/'data'/'synthetic_windows_logons_small.csv'
with small.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)

rng=random.Random(42)
users=[f'lab_user_{i:02d}' for i in range(1,31)]
for day in range(7):
    # Mostly ordinary successes: baseline, not a dataset full of attacks.
    for i in range(500):
        u=rng.randrange(30)
        add(day*86400+rng.randint(0,8*3600),4624,users[u],f'192.0.2.{u+70}',rng.choice([2,3,10]),'baseline_success',f'LAB-WIN{u%8+1:02d}')
    for i in range(15):
        u=rng.randrange(30); t=day*86400+1000+i*300
        add(t,4625,users[u],f'192.0.2.{u+70}',2,'typo_then_success',f'LAB-WIN{u%8+1:02d}')
        add(t+20,4624,users[u],f'192.0.2.{u+70}',2,'typo_then_success',f'LAB-WIN{u%8+1:02d}')
    for i in range(12):
        add(day*86400+i*1800,4625,'svc_lab_legacy','192.0.2.200',5,'stale_service_credentials','LAB-SRV01')
    for i in range(30):
        add(day*86400+18000+i*3,4625,'lab_target','198.51.100.100',3,'failure_burst','LAB-SRV02')
    if day%2==0:
        add(day*86400+18100,4624,'lab_target','198.51.100.100',3,'burst_followed_by_success','LAB-SRV02')
    for i in range(10):
        add(day*86400+22000+i*20,4625,users[i],'203.0.113.100',3,'multi_account_attempts','LAB-SRV02')
    # Low-rate distributed attempts need different reasoning than one noisy IP.
    for i in range(6):
        add(day*86400+23000+i*600,4625,'lab_target',f'198.51.100.{150+i}',3,'distributed_attempts','LAB-SRV02')
    add(day*86400+28000,4625,'lab_unknown','',3,'missing_source')
    add(day*86400+28100,4625,'','203.0.113.200',3,'missing_account')
    # A success BEFORE failures must not be labelled as success-after-failures.
    add(day*86400+29000,4624,'lab_order_test','203.0.113.210',3,'success_before_failure')
    add(day*86400+29060,4625,'lab_order_test','203.0.113.210',3,'success_before_failure')
rows.sort(key=lambda r:r['timestamp'])
out=Path(__file__).resolve().parents[1]/'data'/'synthetic_windows_logons.csv'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('w',encoding='utf-8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print(f'Created {len(rows)} synthetic events: {out}')
summary={'total':len(rows),'event_counts':dict(Counter(str(r['EventCode']) for r in rows)),
         'scenario_counts':dict(Counter(r['scenario'] for r in rows)),
         'missing_source':sum(not r['IpAddress'] for r in rows),
         'missing_account':sum(not r['TargetUserName'] for r in rows),
         'first_utc':rows[0]['timestamp'],'last_utc':rows[-1]['timestamp']}
(root/'data/expected_counts.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
