"""Evaluate scenario records against explicitly defined sample criteria."""
import csv, hashlib, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def load(name, root=ROOT):
    with (root/'data'/name).open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def check_reference_data(root=ROOT):
    assets = {x['asset_id'] for x in load('assets.csv',root)}
    rs = load('risks.csv',root)
    ts = load('treatments.csv',root)
    controls = {x['control_id']:x for x in load('soa-working-register.csv',root)}
    assert len(controls)==93 and len({x['risk_id'] for x in rs})==len(rs)
    assert len(assets)==len(load('assets.csv',root))
    assert {x['risk_id'] for x in ts}=={x['risk_id'] for x in rs}
    for r in rs:
        assert r['asset_id'] in assets
        assert 1<=min(int(r[k]) for k in ('inherent_l','inherent_i','current_l','current_i','target_l','target_i'))
        assert max(int(r[k]) for k in ('inherent_l','inherent_i','current_l','current_i','target_l','target_i'))<=5
        assert len([t for t in ts if t['treatment_id']==r['treatment_id'] and t['risk_id']==r['risk_id']])==1
        assert all(c in controls and r['risk_id'] in controls[c]['risk_ids'].split() for c in r['control_refs'].split())
    return rs, controls

def evaluate(root=ROOT):
    """Return each criterion/record exception, not extrapolated site findings."""
    findings=[]
    def add(test,record,source,condition,reason,risk,owner,action,due):
        if condition:
            findings.append(dict(finding_id=f"F{len(findings)+1:02}",test=test,
                record_id=record,source=source,observation=reason,risk_id=risk,owner=owner,
                proposed_action=action,due_days=due,status='Open; verification pending'))
    for x in load('access-sample.csv',root):
        active=x['active']=='yes'
        add('AC-01',x['record_id'],'access-sample.csv',active and x['privileged']=='yes' and x['mfa']!='yes',
            'Active privileged account has no MFA','R01','IT manager','Require MFA; verify approved exception',14)
        add('AC-01',x['record_id'],'access-sample.csv',active and x['privileged']=='yes' and int(x['review_age_days'])>90,
            'Privileged review exceeds 90-day criterion','R01','IT manager','Review account and document authorisation',14)
        add('AC-02',x['record_id'],'access-sample.csv',active and x['vendor']=='yes' and int(x['expiry_elapsed_days'])>0,
            'Expired vendor account remains active','R05','Engineering manager','Revoke and verify access expiry',7)
    for x in load('restore-sample.csv',root):
        risk='R09' if x['asset_id']=='A09' else 'R03'
        add('BC-01',x['record_id'],'restore-sample.csv',float(x['actual_hours'])>float(x['target_hours']),
            'Sample restore exceeded target hours',risk,'Infrastructure lead','Investigate restore time; repeat test',21)
        add('BC-01',x['record_id'],'restore-sample.csv',x['integrity_verified']!='yes' or x['result']!='restored',
            'Successful verified restoration not evidenced',risk,'Quality manager' if risk=='R09' else 'Infrastructure lead','Verify integrity and repeat recovery check',30)
    for x in load('patch-sample.csv',root):
        add('VM-01',x['record_id'],'patch-sample.csv',x['priority']=='P1' and x['verified_closed']=='no' and int(x['age_days'])>int(x['sla_days']) and x['exception_approved']=='no',
            'Overdue P1 finding without approved exception','R06','IT manager','Obtain remediation and rescan evidence',14)
    for x in load('log-sample.csv',root):
        add('LG-01',x['record_id'],'log-sample.csv',int(x['observed_days'])<int(x['required_retention_days']),
            'Observed retention below scenario requirement','R08','Security lead','Confirm retention and retrieval',30)
        add('LG-01',x['record_id'],'log-sample.csv',x['retrieval_test']!='pass',
            'Retrieval test not evidenced','R08','Security lead','Perform and record retrieval test',30)
    for x in load('training-sample.csv',root):
        add('AW-01',x['record_id'],'training-sample.csv',x['required']=='yes' and x['completed']!='yes',
            'Required awareness training incomplete','R10','IT manager','Assign training and verify completion',30)
    return findings

def main():
    risks, controls=check_reference_data()
    findings=evaluate()
    with (ROOT/'reports'/'audit-findings.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(findings[0]));w.writeheader();w.writerows(findings)
    current=[int(r['current_l'])*int(r['current_i']) for r in risks]
    target=[int(r['target_l'])*int(r['target_i']) for r in risks]
    inputs={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'data').glob('*.csv'))}
    report={'risk_count':len(risks),'current_critical':sum(v>=16 for v in current),
        'current_high':sum(10<=v<=15 for v in current),
        'projected_high_or_critical':sum(v>=10 for v in target),
        'soa_slots':len(controls),'selected_applicability':sum(x['applicability']=='Yes' for x in controls.values()),
        'pending_applicability':sum(x['applicability']=='Undecided' for x in controls.values()),
        'exercise_exceptions':len(findings),'input_sha256':inputs,
        'scope':'Fictional scenario records; no actual organisational conformity conclusion'}
    (ROOT/'reports'/'assessment-summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='input_sha256'},indent=2))
    for f in findings: print(f"{f['finding_id']} {f['test']} {f['record_id']}: {f['observation']}")
if __name__=='__main__': main()
