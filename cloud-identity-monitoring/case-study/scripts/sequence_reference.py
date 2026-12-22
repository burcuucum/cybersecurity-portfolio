"""Offline truth check of the intended sequence rule. Does not execute KQL."""
from datetime import datetime,timedelta,timezone
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
END=datetime(2026,12,1,12,15,tzinfo=timezone.utc)
def evaluate(events,end=END):
    seen={}
    for e in events:
        eid=e['id']
        if eid in seen and seen[eid]!=e: raise ValueError('Conflicting sign-in identifier')
        seen[eid]=e
    active=[e for e in seen.values() if end-timedelta(minutes=15)<=e['time']<=end]
    result=[]
    for success in active:
        if success['result']!='0' or not end-timedelta(minutes=5)<success['time']<=end:continue
        peers=[e for e in active if (e['account'].casefold(),e['ip'])==(success['account'].casefold(),success['ip'])]
        previous=max((e['time'] for e in peers if e['result']=='0' and e['time']<success['time']),default=None)
        failures=[e for e in peers if e['result']=='50126' and success['time']-timedelta(minutes=10)<=e['time']<success['time'] and (previous is None or e['time']>previous)]
        if len(failures)>=5:result.append({'success_id':success['id'],'account':success['account'].casefold(),'ip':success['ip'],'count':len(failures)})
    return sorted(result,key=lambda e:e['success_id'])
def event(eid,minute,result='50126',account='a@example.invalid',ip='192.0.2.10'):
    return {'id':eid,'time':END-timedelta(minutes=15-minute),'result':result,'account':account,'ip':ip}
def cases():
    normal=[event(f'f{i}',i+5) for i in range(5)]+[event('s1',11,'0')]
    return {
        'five followed by success':(normal,1),
        'second success must not reuse failures':(normal+[event('s2',12,'0')],1),
        'different IP not correlated':(normal[:-1]+[event('sx',11,'0',ip='192.0.2.11')],0),
        'different error excluded':(normal[:4]+[event('bad',9,'50074'),event('s1',11,'0')],0),
        'duplicates do not inflate':(normal[:4]+[normal[0],event('s1',11,'0')],0),
        'previous success resets sequence':(normal[:4]+[event('early',9,'0'),event('latef',10),event('s1',11,'0')],0),
        'success outside schedule':(normal[:-1]+[event('s0',10,'0')],0)
    }
def main():
    output=[]
    for name,(events,count) in cases().items():
        actual=evaluate(events)
        assert len(actual)==count,name
        output.append({'case':name,'expected_alerts':count,'actual_alerts':len(actual),'matches':actual})
    r={'scope':'Offline Python reference, synthetic records. KQL syntax and execution not validated in Sentinel.',
        'fixed_end_utc':END.isoformat(),'checks':output}
    (ROOT/'reports'/'sequence-verification.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
if __name__=='__main__':main()
