"""Validate local assets and build a normalized, single-root app archive.
These checks never claim to execute SPL. Run AppInspect separately.
"""
import configparser
import csv
import gzip
import io
import json
import tarfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parents[1]
app=root/'soc_login_review'
config=configparser.ConfigParser()
config.read(app/'default/app.conf',encoding='utf-8-sig')
version=config['launcher']['version']
assert config['id']['version']==version
assert config['id']['name']==config['package']['id']==app.name
with (root/'data/synthetic_windows_logons.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
assert Counter(r['EventCode'] for r in rows)=={'4624':3620,'4625':550}
assert len(rows)==4170
assert sum(not r['IpAddress'] for r in rows)==8
assert sum(not r['TargetUserName'] for r in rows)==7
assert [r['timestamp'] for r in rows]==sorted(r['timestamp'] for r in rows)
for name in ('login_overview','training_overview','login_investigation','training_investigation'):
    view=ET.parse(app/f'default/data/ui/views/{name}.xml')
    assert view.getroot().attrib['version']=='1.1'
    # Layout is one style block inside an HTML panel; no scripts. Splunk inserts the panel as HTML,
    # so an escaped <, > or & inside the rules would reach the browser as an entity and break them.
    styles=view.findall('.//html/style')
    assert len(styles)==1 and not view.findall('.//script'),name
    assert not set(styles[0].text)&set('<>&') and 'url(' not in styles[0].text and '@import' not in styles[0].text,name
    assert view.find('fieldset').attrib['autoRun']=='false'
    searches=view.findall('.//search')
    assert len(searches)==(2 if 'investigation' in name else 11)
    for search in searches:
        q=search.findtext('query')
        assert 'scenario' not in q
        # sum() leaves a blank cell when no event matches; counts must show 0.
        assert 'sum(' not in q,(name,q[-120:])
        assert 'index=$log_index|s$' in q
        assert 'account=$account_filter|s$ src_ip=$ip_filter|s$' in q
        if name.startswith('training'):
            assert search.findtext('earliest')=='0' and search.findtext('latest')=='+10y'
            assert 'strptime(replace(timestamp' in q and '_time>=range_start' in q
        else:
            assert search.findtext('earliest')=='$period.earliest$'
            assert search.findtext('latest')=='$period.latest$'
            assert 'strptime' not in q and 'eval _time=' not in q
    if 'overview' in name:
        assert len(view.findall('.//drilldown/link'))==6
        for link in view.findall('.//drilldown/link'):
            assert '$row.' in link.text and '|u$' in link.text
            assert 'period.earliest=' in link.text and 'period.latest=' in link.text
        sequences=[s.findtext('query') for s in searches if 'streamstats' in s.findtext('query')]
        assert len(sequences)==1
        assert 'sort 0 _time' in sequences[0] and 'son_hata<_time' in sequences[0]
        # Counters and data health come first; the success-after-failure finding is the next panel.
        finding=view.findall('.//panel')[4]
        assert finding.findtext('title').startswith('Önce bakın')
        assert 'streamstats' in finding.findtext('table/search/query')
        # Hours without events must be drawn as 0, not bridged by a line between distant hours.
        charts=view.findall('.//chart')
        assert len(charts)==1
        chart_query=charts[0].findtext('search/query')
        assert 'cont=true' in chart_query and 'cont=false' not in chart_query and chart_query.rstrip().endswith('| fillnull value=0')
        health=view.findall('.//panel')[3]
        assert health.findtext('title')=='Veri sağlığı'
        assert view.find('row').attrib.get('id')=='sayaclar'
        assert all(s.find("option[@name='height']") is not None for s in view.findall('.//single'))
        assert charts[0].find("option[@name='height']") is not None
        if name.startswith('training'):
            assert 'count(eval(time_parse_failed=1)) as ayrismayan_zaman' in health.findtext('table/search/query')
    for table in view.findall('.//table'):
        q=table.findtext('search/query')
        shown=table.findtext('fields')
        link=table.findtext('drilldown/link')
        if link:
            # Readable labels must not break evidence links: every $row.X$ field stays in the results.
            final_table=[line for line in q.splitlines() if line.startswith('| table ')][-1].split()[2:]
            for field in ('account','src_ip'):
                if f'$row.{field}|u$' in link:
                    assert field in final_table,(name,field)
            assert shown,name
        if shown:
            labels=json.loads(shown)
            assert not set(labels)&{'account','src_ip','event_id','deneme','onceki_hatalar','sure_saniye','gerekce'},labels
for filename in ('README.txt','LICENSE','CHANGELOG.txt','metadata/default.meta','static/appIcon.png','static/appIcon_2x.png'):
    assert (app/filename).is_file(),filename
assert len(list((root/'searches').glob('*.spl')))==11
out=root/'dist';out.mkdir(exist_ok=True)
archive=out/f'{app.name}-{version}.tar.gz'
with archive.open('wb') as raw, gzip.GzipFile(filename='',fileobj=raw,mode='wb',mtime=0) as compressed:
    with tarfile.open(fileobj=compressed,mode='w') as tar:
        for path in sorted(app.rglob('*')):
            if not path.is_file():continue
            rel=path.relative_to(app)
            assert not set(rel.parts)&{'local','__pycache__','.git','.venv'}
            content=path.read_bytes()
            if path.suffix in ('.conf','.xml','.meta','.txt') or path.name=='LICENSE':
                content=content.decode('utf-8-sig').replace('\r\n','\n').encode('utf-8')
            info=tarfile.TarInfo(f'{app.name}/{rel.as_posix()}')
            info.size=len(content);info.mode=0o644;info.uid=0;info.gid=0;info.mtime=0
            tar.addfile(info,io.BytesIO(content))
with tarfile.open(archive) as tar:
    for member in tar.getmembers():
        assert member.name.startswith(app.name+'/') and '..' not in member.name.split('/')
        assert member.isfile() and member.mode==0o644
report={'version':version,'fixture_events':len(rows),'counts':dict(Counter(r['EventCode'] for r in rows)),
        'xml_package_checks':'passed','native_dispatch':'bounded selected period','training_dispatch':'epoch to +10y, then parsed-time filtering',
        'new_version_spl_execution':'NOT TESTED by this script; live runs are recorded in docs/TEST-RAPORU.md','real_windows_log_ingestion':'NOT TESTED: no matching local events found',
        'previous_0.2.2':'user-supplied results matched expected totals and five sequence candidates',
        'previous_0.4.0':'installed and live-tested on Splunk Enterprise 10.6.2, patch 5, with the training index; see docs/TEST-RAPORU.md',
        'previous_0.4.1':'installed and live-tested on Splunk Enterprise 10.6.2, patch 5, with the training index; see docs/TEST-RAPORU.md',
        'appinspect':'Run separate official CLI; not represented by these checks'}
(out/'validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2));print(f'Archive: {archive}')

