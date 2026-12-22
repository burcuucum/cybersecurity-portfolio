"""Check risk scores and references in the example register."""
import csv
from pathlib import Path
ROOT = Path(__file__).parent
def read(name):
    with (ROOT/name).open(newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))
assets={r["asset_id"] for r in read("asset-inventory.csv")}
risks=read("risk-register.csv")
treatments=read("treatment-plan.csv")
assert len({r["risk_id"] for r in risks})==len(risks)
for r in risks:
    assert r["asset_id"] in assets
    for prefix in ("","target_"):
        l,i=int(r[prefix+"likelihood"]),int(r[prefix+"impact"])
        assert 1<=l<=5 and 1<=i<=5
        field="inherent_score" if not prefix else "target_residual_score"
        assert int(r[field])==l*i, r["risk_id"]
    assert sum(t["risk_id"]==r["risk_id"] for t in treatments)==1
print(f"Checked {len(risks)} risks, {len(assets)} assets and {len(treatments)} treatment actions.")
