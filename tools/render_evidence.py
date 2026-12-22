"""Render reproducible, offline evidence figures from the portfolio's output files.

Requires matplotlib. This does not capture or imitate any vendor dashboard.
"""
from pathlib import Path
from collections import Counter
import csv, json, re, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = Path(__file__).resolve().parents[1]
INK="#173343"; MUTED="#486373"; TEAL="#087E84"; PALE="#E9F3F3"
LINE="#D8E4E8"; WHITE="#FFFFFF"; BG="#F2F6F7"; RED="#AE4745"; AMBER="#BC8332"; SLATE="#4B687B"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10})
def load_csv(path):
    with (ROOT/path).open(newline="",encoding="utf-8") as f:return list(csv.DictReader(f))
def load_json(path):return json.loads((ROOT/path).read_text())
def execution(project):
    text=(ROOT/project/"evidence/execution.txt").read_text()
    lines=[s for s in text.splitlines() if s.startswith(("$ python","Ran ","OK","Exit code:","6 alerts","Selected ","{","Checked ","Three reference","Four illustrative"))]
    return "\n".join(lines)
def setup(title,sub,metrics):
    fig=plt.figure(figsize=(13.6,8.4),dpi=130,facecolor=BG)
    ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
    def rect(x,y,w,h,color,edge=None,r=.009):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f"round,pad=0,rounding_size={r}",facecolor=color,edgecolor=edge or color,linewidth=1))
    rect(.035,.765,.93,.19,WHITE,LINE)
    ax.add_patch(Rectangle((.035,.949),.93,.007,color=TEAL))
    ax.text(.055,.917,"OFFLINE SECURITY CASE STUDY",color=TEAL,fontsize=9,fontweight="bold")
    ax.text(.055,.865,title,color=INK,fontsize=24,fontweight="bold")
    ax.text(.055,.808,sub,color=MUTED,fontsize=10.4)
    cardw=.297
    for i,(val,lbl) in enumerate(metrics):
        x=.035+i*(cardw+.0195);rect(x,.66,cardw,.085,WHITE,LINE)
        ax.text(x+.014,.708,str(val),fontsize=19,color=TEAL,fontweight="bold",va='center')
        ax.text(x+.014,.675,lbl,fontsize=9.4,color=MUTED)
    return fig,ax,rect
def panel(fig,ax,rect,x,y,w,h,title):
    rect(x,y,w,h,WHITE,LINE)
    ax.text(x+.018,y+h-.034,title,fontsize=12.8,color=INK,fontweight="bold")
    return [x+.018,y+.02,w-.036,h-.068]
def table(fig,bounds,headers,rows,widths):
    a=fig.add_axes(bounds);a.axis("off")
    t=a.table(cellText=rows,colLabels=headers,loc='upper left',cellLoc='left',colLoc='left',colWidths=widths,bbox=[0,0,1,1])
    t.auto_set_font_size(False);t.set_fontsize(9.1)
    for (ri,ci),cell in t.get_celld().items():
        cell.set_edgecolor(LINE);cell.set_linewidth(.55)
        cell.set_facecolor("#DFEBEE" if ri==0 else (WHITE if ri%2==0 else "#F0F5F6"))
        cell.set_text_props(color=INK,fontweight="bold" if ri==0 else "normal",va="center")
        cell.PAD=.055
def bars(fig,bounds,labels,values,colors,maximum=None,unit=""):
    a=fig.add_axes(bounds,facecolor=WHITE);y=list(range(len(labels)))
    a.barh(y,values,color=colors,height=.5)
    a.set_yticks(y,labels=labels,fontsize=9.5,color=INK)
    a.invert_yaxis();maxv=maximum or max(values)
    a.set_xlim(0,maxv*1.18);a.tick_params(axis="both",length=0,labelbottom=False)
    for i,v in enumerate(values):a.text(v+maxv*.028,i,f"{v:,}{unit}",va="center",color=INK,fontweight="bold")
    for s in a.spines.values():s.set_visible(False)
    a.set_axisbelow(True);a.grid(axis="x",alpha=.14,color=SLATE)
def heatmap(fig,bounds):
    a=fig.add_axes(bounds);a.set_xlim(0,5);a.set_ylim(0,5);a.set_aspect("equal")
    for l in range(1,6):
        for i in range(1,6):
            s=l*i;c="#E6F0DF" if s<=4 else "#F9E7AA" if s<=9 else "#F6C18B" if s<=15 else "#ECA9A5"
            a.add_patch(Rectangle((i-1,l-1),1,1,facecolor=c,edgecolor=WHITE,linewidth=1.5))
            a.text(i-.5,l-.5,str(s),ha='center',va='center',color=INK,fontweight='bold',fontsize=10)
    a.set_xticks([x+.5 for x in range(5)],labels=range(1,6));a.set_yticks([x+.5 for x in range(5)],labels=range(1,6))
    a.set_xlabel("Impact (1–5)",color=MUTED);a.set_ylabel("Likelihood (1–5)",color=MUTED)
    a.tick_params(length=0,color=MUTED)
    for s in a.spines.values():s.set_visible(False)
def concluding(ax,rect,project,decision):
    rect(.035,.077,.93,.122,PALE,LINE)
    ax.text(.053,.166,"ANALYST ASSESSMENT",fontsize=9,color=TEAL,fontweight="bold")
    ax.text(.053,.108,"\n".join(textwrap.wrap(decision,width=135)),fontsize=10.5,color=INK,va='center')
    ax.text(.035,.036,"Source: repository fixtures and outputs. Fictional dataset. No live SIEM, cloud or production telemetry.",fontsize=8.8,color=MUTED)
def export(fig,project):
    dest=ROOT/project/"evidence/results-dashboard.png";fig.savefig(dest,facecolor=BG,dpi=130);plt.close(fig)
    print(dest.relative_to(ROOT))
def wrap(s,n):return "\n".join(textwrap.wrap(str(s),n))
def proof(fig,ax,rect,project):
    # Exact recorded stdout/commands remain in a plain-text evidence file.
    contents=execution(project).splitlines()
    selected=[]
    for s in contents:
        if s.startswith("$ python"):selected.append(s)
        elif s.startswith("Ran") or s.startswith("OK") or s.startswith("Exit code") or s.startswith("Checked") or s.startswith("Three") or s.startswith("Four") or s.startswith("Selected") or s.startswith("6 alerts") or s.startswith("{"):selected.append(s)
    # Visible excerpt is selected verbatim, without reconstructing a terminal UI.
    line=" | ".join(s for s in selected if not s.startswith("$ python") and not s.startswith("Exit code"))
    ax.text(.053,.222,wrap("Execution output: "+line,145),fontsize=9, color=MUTED,va="bottom")
def run():
    p="soc-auth-monitoring";a=load_json(f"{p}/reports/alerts.json");r=Counter(x["rule_id"] for x in a);sev=Counter(x["severity"] for x in a)
    n=sum(1 for l in (ROOT/p/"data/auth-events.jsonl").read_text().splitlines() if l)
    fig,ax,rect=setup("Authentication monitoring results","Custom Python detector / synthetic endpoint authentication logs",[(n,"Events processed"),(len(a),"Alerts generated"),(13,"Unit tests passed")])
    b=panel(fig,ax,rect,.035,.29,.36,.345,"Alerts by severity");b[0]+=.12;b[2]-=.125
    bars(fig,b,["High","Medium"],[sev["high"],sev["medium"]],[RED,TEAL],len(a))
    b=panel(fig,ax,rect,.41,.29,.555,.345,"Detection rule output")
    table(fig,b,["Rule","Signal","Alerts"],[(key,wrap({"AUTH-001":"Repeated failures","AUTH-002":"Multiple accounts","AUTH-003":"Success after failures","AUTH-004":"Privilege change"}[key],28),v) for key,v in sorted(r.items())],[.23,.60,.17])
    proof(fig,ax,rect,p);concluding(ax,rect,p,"Prioritise the WS-12 success following six failures. Check identity and session context; similar WS-07 activity may be a benign password error.");export(fig,p)
    p="incident-response";a=load_csv(f"{p}/reports/timeline.csv");s=load_csv(f"{p}/evidence/events.csv")
    fig,ax,rect=setup("Suspicious email investigation","Incident IR-01 / Evidence-linked tabletop timeline",[(len(s),"Input records"),(len(a),"Related observations"),(2,"Unit tests passed")])
    b=panel(fig,ax,rect,.035,.29,.93,.345,"Correlated evidence timeline (UTC)")
    table(fig,b,["Time","ID","Source","Observed evidence"],[(x["timestamp"][11:19],x["event_id"],x["source"],wrap(x["detail"],79)) for x in a],[.12,.09,.18,.61])
    proof(fig,ax,rect,p);concluding(ax,rect,p,"Escalate suspected compromise, preserve evidence and verify the endpoint. The records do not establish malware execution, credential theft or data transfer.");export(fig,p)
    p="vulnerability-management";bfr=load_csv(f"{p}/data/before.csv");aft=load_csv(f"{p}/data/after.csv");d=load_json(f"{p}/reports/comparison.json")
    fig,ax,rect=setup("Vulnerability remediation tracking","Simulated baseline and follow-up scan comparison",[(len(bfr),"Baseline findings"),(len(aft),"Follow-up findings"),(5,"Unit tests passed")])
    b=panel(fig,ax,rect,.035,.29,.40,.345,"Findings per scan");b[0]+=.10;b[2]-=.105
    bars(fig,b,["Baseline","Follow-up"],[len(bfr),len(aft)],[SLATE,TEAL],len(bfr))
    b=panel(fig,ax,rect,.45,.29,.515,.345,"Follow-up disposition");table(fig,b,["Status","Count","Interpretation"],[("Not observed",d["counts"]["not_observed_on_rescan"],"Verify closure evidence"),("Open",d["counts"]["open"],"Treatment outstanding"),("New",d["counts"]["new"],"Validate and prioritise"),("Unverified",d["counts"]["unverified"],"Coverage unavailable")],[.33,.15,.52])
    proof(fig,ax,rect,p);concluding(ax,rect,p,"The synthetic finding count fell by 50%. Four findings were not observed on covered rescans, but a missing finding alone is not proof of successful remediation.");export(fig,p)
    p="iso27001-risk";r=load_csv(f"{p}/risk-register.csv");s=load_csv(f"{p}/asset-inventory.csv");t=load_csv(f"{p}/treatment-plan.csv")
    fig,ax,rect=setup("Information security risk assessment","ISO/IEC 27001-informed hypothetical risk process",[(len(s),"Assets in scope"),(len(r),"Risks assessed"),(len(t),"Treatment actions")])
    b=panel(fig,ax,rect,.035,.29,.38,.345,"Risk matrix (score = L × I)");b[0]+=.055;b[1]+=.025;b[2]-=.055;b[3]-=.025;heatmap(fig,b)
    b=panel(fig,ax,rect,.43,.29,.535,.345,"Inherent and target residual scores")
    lab=["Identity","Scheduling","Backups","Payroll","Supplier access","Endpoints"]
    table(fig,b,["Risk","Inherent","Target"],[(x["risk_id"]+" "+lab[i],x["inherent_score"],x["target_residual_score"]) for i,x in enumerate(r)],[.56,.23,.21])
    proof(fig,ax,rect,p);concluding(ax,rect,p,"Identity compromise and supplier access receive the highest inherent scores. Target residual scores are proposed; control evidence is needed before accepting them.");export(fig,p)
    p="cloud-identity-monitoring";r=load_csv(f"{p}/data/signins.csv");d=load_json(f"{p}/reports/expected-results.json")
    fig,ax,rect=setup("Cloud identity detection logic","Candidate Sentinel KQL / Independent offline Python reference calculation",[(len(r),"Synthetic sign-in records"),(3,"Candidate queries"),(3,"Reference assertions passed")])
    b=panel(fig,ax,rect,.035,.29,.93,.345,"Expected results from the fixed test window")
    rows=[("Repeated credential failures",x["user"]+" / "+x["ip"],str(x["count"])+" failures") for x in d["failed_signins"]]+[("Multi-account failures",x["ip"],str(x["distinct_accounts"])+" accounts") for x in d["multi_account"]]+[("Success after failures",x["user"]+" / "+x["ip"],str(x["failures"])+" prior failures") for x in d["success_after_failures"]]
    table(fig,b,["Query design","Source / identity","Expected match"],rows,[.33,.45,.22])
    proof(fig,ax,rect,p);concluding(ax,rect,p,"The Python reference calculation checks intended logic on the synthetic fixture. The KQL query files have not yet been executed in a Microsoft Sentinel or Azure workspace.");export(fig,p)
    p="manufacturing-ot-risk";r=load_csv(f"{p}/ot-risk-register.csv");d=load_csv(f"{p}/impact-scenarios.csv")
    fig,ax,rect=setup("Manufacturing OT risk assessment","Fictional food processing facility / Operational continuity",[(len(r),"Risk scenarios"),(sum(int(x["score"])>=16 for x in r),"Critical risks"),(len(d),"Downtime scenarios")])
    b=panel(fig,ax,rect,.035,.29,.45,.345,"Risk priorities")
    table(fig,b,["Asset","Score"],[(x["asset"],x["score"]) for x in sorted(r,key=lambda x:int(x["score"]),reverse=True)],[.76,.24])
    b=panel(fig,ax,rect,.50,.29,.465,.345,"Illustrative lost contribution (GBP)");b[0]+=.095;b[2]-=.10
    vals=[int(float(i["illustrative_lost_contribution_gbp"])) for i in d]
    bars(fig,b,[i["downtime_hours"]+" h" for i in d],vals,[TEAL]*len(vals),max(vals))
    proof(fig,ax,rect,p);concluding(ax,rect,p,"Protect safe production and quality before system recovery. Segmentation and controlled supplier access are the highest priorities; downtime estimates use fictional assumptions.");export(fig,p)
if __name__=="__main__":run()
