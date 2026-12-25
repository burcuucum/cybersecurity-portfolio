"""Run from any folder with a checkout of the portfolio as the argument."""
import csv, sys, json, hashlib
from collections import Counter
from pathlib import Path
root = Path(sys.argv[1])
out = Path(__file__).resolve().parent
def rows(case, name):
    with (root/case/'case-study/data'/name).open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
iso, ot = 'iso27001-risk','manufacturing-ot-risk'
for case in [iso,ot]:
    risks=rows(case,'risks.csv')
    print(case,len(risks))
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 790 370" font-family="Arial,sans-serif" fill="#183348"><rect width="790" height="370" fill="#f6f8fa"/>']
    for offset,phase in [(0,'current'),(395,'target')]:
        c=Counter((int(r[phase+'_l']),int(r[phase+'_i'])) for r in risks)
        assert all(1<=l<=5 and 1<=i<=5 for l,i in c)
        svg.append(f'<text x="{offset+55}" y="32" font-size="19" font-weight="bold">{phase.title()} {"estimate" if not offset else "if actions work"}</text>')
        for l in range(1,6):
            y=50+(5-l)*49
            svg.append(f'<text x="{offset+36}" y="{y+29}">{l}</text>')
            for i in range(1,6):
                x=offset+55+(i-1)*60
                n=c[l,i]
                colour=['#e2e9ef','#bce2db','#6bc3b4','#248073','#12594f'][min(n,4)]
                ink='white' if n>=3 else '#183348'
                svg.append(f'<rect x="{x}" y="{y}" width="57" height="46" rx="4" fill="{colour}"/><text x="{x+28}" y="{y+29}" fill="{ink}" text-anchor="middle">{n}</text>')
                if l==1:svg.append(f'<text x="{x+23}" y="316">{i}</text>')
        svg.append(f'<text x="{offset+55}" y="348">Impact across · Likelihood up</text>')
    (out/(case+'.svg')).write_text(''.join(svg)+'</svg>')
for r in rows(iso,'restore-sample.csv'):
    print(r['record_id'],round(float(r['actual_hours'])-float(r['target_hours']),2),'hours vs target, integrity verified',r['integrity_verified'])
services=rows(ot,'bia.csv')
by_asset={s['asset_id']:s for s in services}
for s in services:
    if s['dependency']:
        d=by_asset[s['dependency']]
        print(s['service_id'],'depends on',d['service_id'],'headroom (h)',float(s['rto_hours'])-float(d['rto_hours']))
soc=root/'soc-auth-monitoring/case-study'
raw=(soc/'evidence/application-auth.jsonl').read_bytes()
report=json.loads((soc/'reports/detection-assessment.json').read_text())
assert hashlib.sha256(raw).hexdigest()==report['capture']['log_sha256']
events=sorted(map(json.loads,raw.splitlines()),key=lambda x:x['timestamp'])
assert len(events)==len(set(e['event_id'] for e in events))
print(Counter(e['result'] for e in events))
with (out.parent/'monitoring/timeline.csv').open('w') as f:
    w=csv.writer(f)
    w.writerow(['UTC','event','source_alias','demo_account','result'])
    for e in events:
        if e['source_ip'] in report['baseline_alert_sources']:
            w.writerow([e['timestamp'],e['event_id'],'S'+e['source_ip'].split('.')[-1],e['account'],e['result']])
