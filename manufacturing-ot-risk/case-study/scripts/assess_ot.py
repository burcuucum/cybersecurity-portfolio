"""Verify scenario risk links, BIA targets and tabletop decision gates."""
import csv, json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name):
    with (ROOT/'data'/name).open(newline='',encoding='utf-8') as f:
        return list(csv.DictReader(f))
def restart_gate(record):
    return all(record[x]=='yes' for x in ('safety_ok','quality_ok','engineering_ok','recovery_verified'))
def impact(hours,units=1200,contribution=0.30,catchup=0,recovery=0,scrap=0):
    if min(hours,units,contribution,recovery,scrap)<0 or not 0<=catchup<=1:
        raise ValueError('Non-negative inputs and catch-up fraction 0–1 required')
    lost_units=hours*units*(1-catchup)
    return round(lost_units,2),round(lost_units*contribution+recovery+scrap,2)
def assess():
    assets={x['asset_id']:x for x in load('assets.csv')}
    zones={x['zone'] for x in load('zones.csv')}
    assert all(x['zone'] in zones for x in assets.values())
    assert all(x['from_zone'] in zones and x['to_zone'] in zones for x in load('conduits.csv'))
    assert not any(x['from_zone']=='Z4' and x['to_zone'] in {'Z1','Z2','Z0','ZS'} for x in load('conduits.csv'))
    risks=load('risks.csv'); actions=load('roadmap.csv')
    for r in risks:
        assert r['asset_id'] in assets
        assert all(1<=int(r[k])<=5 for k in ('current_l','current_i','target_l','target_i'))
        assert len([x for x in actions if x['action_id']==r['action_id'] and x['risk_id']==r['risk_id']])==1
    bia=load('bia.csv')
    for b in bia:
        assert b['asset_id'] in assets and (not b['dependency'] or b['dependency'] in assets)
        assert 0<=float(b['rpo_hours']) and 0<float(b['rto_hours'])<float(b['mtpd_hours'])
    decisions=[{'inject_id':d['inject_id'],'minute':int(d['minute']),'exercise_gate':'PROPOSED APPROVAL' if restart_gate(d) else 'HOLD'} for d in load('tabletop-decisions.csv')]
    vendor=[{'request_id':x['request_id'],'exceptions':'; '.join(reason for condition,reason in [
        (x['named_account']!='yes','not named'),(x['approved']!='yes','not approved'),
        (int(x['revoked_hour'])>int(x['end_hour']),'late revocation'),(x['session_review']!='yes','session review missing')] if condition)}
        for x in load('vendor-access-sample.csv')]
    impacts=[dict(hours=h,units_not_recovered=impact(h)[0],illustrative_contribution_loss_gbp=impact(h)[1]) for h in (1,4,8,24)]
    return {'assets':len(assets),'zones':len(zones),'conduits':len(load('conduits.csv')),'risks':len(risks),
        'critical_current':sum(int(r['current_l'])*int(r['current_i'])>=16 for r in risks),
        'high_current':sum(10<=int(r['current_l'])*int(r['current_i'])<=15 for r in risks),
        'bia_services':len(bia),'decisions':decisions,'vendor_results':vendor,'impact':impacts,
        'input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'data').glob('*.csv'))},
        'scope':'Fictional inputs; no operational controls or safety functions were tested.'}
if __name__=='__main__':
    r=assess()
    (ROOT/'reports'/'exercise-results.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({k:v for k,v in r.items() if k!='input_sha256'},indent=2))
