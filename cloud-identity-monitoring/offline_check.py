"""Independently calculate expected KQL results for a fixed synthetic window.

This is a Python reference calculation, not a KQL engine.
"""
from collections import Counter, defaultdict
from datetime import datetime, timedelta
import csv, json
from pathlib import Path

ROOT=Path(__file__).parent
def dt(value):
    return datetime.fromisoformat(value.replace("Z","+00:00"))

def expected(rows, end):
    window=[r for r in rows if end-timedelta(minutes=10)<=dt(r["TimeGenerated"])<=end]
    failures=[r for r in window if r["ResultType"]=="50126"]
    counts=Counter((r["IPAddress"],r["UserPrincipalName"]) for r in failures)
    accounts=defaultdict(set)
    for ip,user in counts:
        accounts[ip].add(user)
    successful=[]
    for r in window:
        if r["ResultType"]!="0":
            continue
        count=sum(f["IPAddress"]==r["IPAddress"] and f["UserPrincipalName"]==r["UserPrincipalName"]
                  and dt(f["TimeGenerated"])<dt(r["TimeGenerated"]) for f in failures)
        if count>=5:
            successful.append({"ip":r["IPAddress"],"user":r["UserPrincipalName"],"failures":count})
    return {
        "failed_signins":[{"ip":ip,"user":user,"count":n} for (ip,user),n in sorted(counts.items()) if n>=5],
        "multi_account":[{"ip":ip,"distinct_accounts":len(users)} for ip,users in sorted(accounts.items()) if len(users)>=4],
        "success_after_failures":successful
    }

def main():
    with (ROOT/"data/signins.csv").open(newline="") as f:
        rows=list(csv.DictReader(f))
    result=expected(rows,dt("2026-12-01T12:10:00Z"))
    assert len(result["failed_signins"])==1 and result["failed_signins"][0]["count"]==5
    assert len(result["multi_account"])==1 and result["multi_account"][0]["distinct_accounts"]==4
    assert len(result["success_after_failures"])==1
    (ROOT/"reports/expected-results.json").write_text(json.dumps(result,indent=2)+"\n")
    print("Three reference result checks passed.")
if __name__=="__main__":
    main()
