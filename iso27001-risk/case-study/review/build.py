"""Build the educational review using fictional inputs only."""
import csv
from pathlib import Path
from collections import Counter

here = Path(__file__).resolve().parent

def read(name):
    with (here.parent / name).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

def save(name, lines):
    (here / name).write_text('\n'.join(lines)+'\n', encoding='utf-8')

risks = {r['risk_id']: r for r in read('data/risks.csv')}
controls = read('data/soa-working-register.csv')
notes = (here/'decisions.txt').read_text().splitlines()
expected = [f'A.{g}.{i}' for g,n in enumerate([37,8,14,34],5) for i in range(1,n+1)]
assert [c['control_id'] for c in controls] == expected and len(notes)==93
owners = {'A.5.6':'Security lead','A.5.7':'Security lead','A.5.22':'Procurement lead',
          'A.5.36':'Independent reviewer','A.5.35':'Site director','A.6.3':'HR manager',
          'A.6.5':'HR manager','A.6.8':'Security lead','A.8.20':'IT manager',
          'A.8.21':'IT manager','A.8.22':'IT manager','A.8.34':'Security lead'}
owners.update({key:'IT manager' for key in ['A.8.4','A.8.25','A.8.28']})
checks=(here/'checks.txt').read_text().splitlines()
assert len(checks)==len(notes)
links={key:[] for key in risks}
detail=['# Gap assessment by control','',
        'Read alongside the [SoA](soa.md) and [scope assumptions](scope-decisions.md). An unanswered question is an evidence gap. Only the [sample exceptions](../reports/audit-findings.csv) represent failed exercise checks. The last column links each proposed action to a risk treatment for co-ordination.','']
rows = ['# Draft Statement of Applicability','',
        'Each row is a proposal for Northfield Foods. All approvals are pending. The primary risk explains the decision. See the [seven scope decisions](scope-decisions.md). Other original links remain in the [baseline](../data/soa-working-register.csv). Evidence is requested, not received.','']
counts = Counter()
for c,line,check in zip(controls,notes,checks):
    ref=c['control_id']
    key,why,proof=line.split('|')
    risk='R'+key.strip('?')
    decision='Open' if key.startswith('?') else 'Include'
    status=c['implementation_status']
    gap,action=check.split('|')
    assert all([gap,action,why,proof,status])
    links[risk].append(ref)
    if ref.endswith('.1'):
        detail.extend(['','## '+['Organisation','People','Physical safeguards','Technology'][int(ref[2])-5],'',
                       '| Ref | Gap or uncertainty | Proposed action | Plan |','|---|---|---|---|'])
    detail.append(f"| {ref} | {gap} | {action} | {risks[risk]['treatment_id']} |")
    counts[decision]+=1
    counts[status]+=1
    if ref.endswith('.1'):
        rows += ['## '+['Organisation','People','Physical safeguards','Technology'][int(ref[2])-5],'',
                 '| Ref | Proposal | Reason and primary risk | Proposed owner | Baseline status | Evidence to request |',
                 '|---|---|---|---|---|---|']
    owner=owners.get(ref,risks[risk]['owner'])
    rows.append(f'| {ref} | {decision} | {why} ({risk}) | {owner} | {status} | {proof} |')
save('gaps.md',detail)
assert counts['Include']==92 and counts['Open']==1 and counts['Not assessed']==70
save('soa.md',rows)
findings=read('reports/audit-findings.csv')
acceptance={a['risk_id']:a for a in read('reports/risk-acceptance-register.csv')}
plan=['# Treatment and residual risk review','',
      'All actions are proposed. Days run from approval of the plan. No residual score has been verified or accepted. [Scoring method](../reports/risk-method.md) · [Original exceptions](../reports/audit-findings.csv)','']
plan += ['## Additional work under the revised assumptions','',
         'The [control actions](gaps.md) use the same treatment IDs. The original deadlines below apply to the original actions. The following checks have separate proposed deadlines from approval. No test has been performed.','',
         '| Plan | Owner and timing | Evidence needed before reassessment |','|---|---|---|',
         '| T12 · S1 | Procurement lead, 30 days | Export a sample mailbox, verify readability and obtain the provider’s exit terms. Review the effect on email continuity. |',
         '| T04 and T06 · S2 | HR and IT managers, 14 days | Match the laptop to the loan record and demonstrate an authorised payroll session using dummy data. Check that local copies are dealt with under the agreed policy. |',
         '| T07 · S3 | IT manager, 21 days | Review repository access, reject a malformed order and reconcile the count and totals for a valid batch. Finance should witness a rollback test. |',
         '| T12 · S4 | Procurement lead, 30 days | Establish whether a supplier writes code. Record the scope decision and request development assurance if applicable. Keep A.8.30 open pending evidence. |','',
         'The original scores are retained for comparison. Reassess exposure with the owners after checking the assumptions. Do not reduce a score on the strength of a planned action.','']
def score(r,stage):
    a,b=[int(r[stage+'_'+k]) for k in ('l','i')]
    assert 1<=a<=5 and 1<=b<=5
    v=a*b
    band='critical' if v>=16 else 'high' if v>=10 else 'medium' if v>=5 else 'low'
    return f'{a} × {b} = {v} ({band})', v

actions=read('data/treatments.csv')
assert len(actions)==len(risks)==12 and len(findings)==9
for t in sorted(actions,key=lambda t:int(t['due_days'])):
    k=t['risk_id']
    r=risks[k]
    assert r['treatment_id']==t['treatment_id']
    initial,current,target=[score(r,s) for s in ('inherent','current','target')]
    assert [current[1],target[1]]==[int(acceptance[k][s+'_score']) for s in ('current','target')]
    gaps=[f"{f['finding_id']} ({f['record_id']}) — {f['observation']}" for f in findings if f['risk_id']==k]
    route='Escalate for further treatment or a time-limited leadership decision.' if target[1]>=10 else ('Request owner and ISMS lead review after verification.' if target[1]>=5 else 'Ask the owner to document a decision after verification.')
    plan += [f"## {k} · {r['scenario']}",'',
             f"**{t['owner']} · {t['treatment_id']} · within {t['due_days']} days**",'',
             f"Inherent {initial[0]} → current {current[0]} → projected residual {target[0]}.",'',
             'Basis — '+r['rating_basis']+'.','',
             'Related control actions — '+', '.join(links[k])+'.','',
             *['- '+g for g in gaps or ['No linked exception in the sample. Effectiveness remains unconfirmed.']],'',
             '- Proposed action — '+t['action'].replace('; ', ', then ')+'.',
             '- Evidence — '+t['required_evidence']+'.',
             '- Verification — '+t['verification_criterion'].replace('; ', ' and ')+'.',
             '- Decision — '+route,'']
save('treatment.md',plan)
print(dict(counts))
