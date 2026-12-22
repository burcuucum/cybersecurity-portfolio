"""Render figures from the case-study results. These are charts, not platform screenshots."""
from pathlib import Path
import json
from collections import Counter
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
INK='#22384A'; BLUE='#336B87'; TEAL='#2D897F'; AMBER='#D39C56'; RED='#B95950'; GREY='#6F8090'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':INK,'axes.labelcolor':INK,'axes.titleweight':'bold','axes.edgecolor':'#BAC7CD','xtick.color':INK,'ytick.color':INK})
def get(folder,path):return json.loads((ROOT/folder/'case-study'/path).read_text())
def fig(title,subtitle):
 f=plt.figure(figsize=(11,5.8),facecolor='#F6F8FA')
 f.text(.055,.925,title,fontsize=20,weight='bold',color=INK)
 f.text(.055,.865,subtitle,fontsize=10,color=GREY)
 return f
def panel(f,rect,title):
 ax=f.add_axes(rect,facecolor='white');ax.set_title(title,loc='left',pad=13,fontsize=12)
 for side in ['top','right']:ax.spines[side].set_visible(False)
 ax.grid(axis='x',color='#e0e7eb',linewidth=.8);ax.set_axisbelow(True)
 return ax
def save(f,folder):
 dest=ROOT/folder/'case-study'/'evidence'/'results.png'
 f.savefig(dest,dpi=145,facecolor=f.get_facecolor());plt.close(f)
 # Compact indexed PNG without changing content.
 try:
  from PIL import Image
  Image.open(dest).convert('RGB').quantize(colors=192,method=2).save(dest,optimize=True)
 except ImportError: pass
def barh(ax,labels,vals,colors):
 y=np.arange(len(labels));ax.barh(y,vals,color=colors,height=.55);ax.set_yticks(y,labels);ax.invert_yaxis();ax.set_xlim(0,max(vals+[1])*1.24)
 for i,v in enumerate(vals):ax.text(v+max(vals+[1])*.035,i,str(v),va='center',weight='bold')
r=get('iso27001-risk','reports/assessment-summary.json')
f=fig('ISMS assessment: exercise findings','Fictional records; actual audit checks and risk-register calculations.')
a=panel(f,[.20,.17,.32,.58],'Current estimated risk');barh(a,['Critical','High','Other'],[r['current_critical'],r['current_high'],r['risk_count']-r['current_critical']-r['current_high']],[RED,AMBER,TEAL])
b=panel(f,[.70,.17,.25,.58],'SoA review status');barh(b,['Selected','Pending'],[r['selected_applicability'],r['pending_applicability']],[TEAL,GREY])
f.text(.055,.055,f"{r['risk_count']} risk records | {r['exercise_exceptions']} criterion exceptions | no treatment or risk acceptance verified",fontsize=10,color=GREY);save(f,'iso27001-risk')
r=get('manufacturing-ot-risk','reports/exercise-results.json')
f=fig('OT continuity: where to prioritise','Fictional throughput and contribution assumptions; no employer or live plant data.')
a=panel(f,[.12,.18,.49,.54],'Lost contribution (£), no catch-up')
x=[v['hours'] for v in r['impact']];y=[v['illustrative_contribution_loss_gbp'] for v in r['impact']]
a.bar([str(i) for i in x],y,color=BLUE);a.set_xlabel('Downtime (hours)');a.set_ylim(0,max(y)*1.22);a.grid(axis='y',color='#DDE4E9')
for i,v in enumerate(y):a.text(i,v+max(y)*.045,f'£{v:,.0f}',ha='center',weight='bold',fontsize=10)
b=panel(f,[.75,.18,.19,.54],'Restart exercise');barh(b,['Hold','Proposed\napproval'],[sum(d['exercise_gate']=='HOLD' for d in r['decisions']),sum(d['exercise_gate']!='HOLD' for d in r['decisions'])],[AMBER,TEAL])
f.text(.055,.055,f"{r['assets']} assets | {r['zones']} zones | {r['bia_services']} recovery objectives | actual restart not performed",fontsize=10,color=GREY);save(f,'manufacturing-ot-risk')
r=get('soc-auth-monitoring','reports/detection-assessment.json')
f=fig('Authentication monitoring: local HTTP lab','Actual loopback application logs; synthetic accounts and labelled scenarios. Not an enterprise SIEM.')
a=panel(f,[.18,.19,.33,.54],'HTTP sign-in outcomes');barh(a,['Successful','Denied'],[r['results_by_status']['success'],r['results_by_status']['failure']],[TEAL,AMBER])
b=panel(f,[.68,.19,.26,.54],'Baseline source triage');m=r['baseline_metrics'];barh(b,['True positive','False positive','False negative','True negative'],[m['tp'],m['fp'],m['fn'],m['tn']],[TEAL,AMBER,RED,GREY])
f.text(.055,.055,f"{r['events']} actual requests | {len(r['baseline_alert_sources'])} flagged sources | precision {m['precision']:.0%}, recall {m['recall']:.0%}, exercise only",fontsize=10,color=GREY);save(f,'soc-auth-monitoring')
r=get('vulnerability-management','evidence/http-responses.json')
f=fig('Owned web service: verification after hardening','Same local checks before and after configuration changes; no CVEs assigned to these observations.')
a=panel(f,[.20,.19,.42,.55],'Observed configuration issues');barh(a,['Baseline','Follow-up'],[r['baseline_count'],r['followup_count']],[RED,TEAL])
f.text(.68,.71,'What changed',weight='bold',fontsize=12)
for i,item in enumerate(['Anti-sniffing header','Content security policy','Referrer policy','Demo diagnostics route']):f.text(.68,.62-i*.1,item,fontsize=11)
f.text(.055,.055,'HTTP responses were captured directly from the service. This is not a scanner export or production scan.',fontsize=10,color=GREY);save(f,'vulnerability-management')
r=get('incident-response','reports/evidence-analysis.json')
f=fig('Incident evidence: packet and email analysis','Original synthetic specimen; actual binary PCAP parsing and SHA-256 calculations. No live packet capture.')
a=panel(f,[.22,.16,.64,.60],'Sequence in the five-packet fixture')
for i,row in enumerate(r['packets']):
 a.scatter(i+1,i,s=75,c=TEAL if row['protocol']=='UDP' else BLUE,zorder=3)
 a.text(i+1+.12,i,row['detail'],va='center',fontsize=10)
a.set_yticks(range(5),['DNS query','DNS response','TCP SYN','TCP SYN-ACK','TCP ACK']);a.set_xlim(.5,7.6);a.set_xticks(range(1,6));a.invert_yaxis();a.set_xlabel('Packet number')
f.text(.055,.055,'DNS and handshake do not prove malware, payload transfer, or exfiltration. Attachment is harmless training text.',fontsize=10,color=GREY);save(f,'incident-response')
r=get('cloud-identity-monitoring','reports/sequence-verification.json')
f=fig('Cloud identity: sequence reference checks','Offline Python logic only; no live KQL execution or Sentinel workspace.')
a=panel(f,[.39,.15,.52,.63],'Expected vs calculated alert count')
labels=[x['case'] for x in r['checks']];vals=[x['actual_alerts'] for x in r['checks']]
barh(a,labels,vals,[TEAL]*len(vals))
f.text(.055,.055,f"{len(vals)} scenarios matched expected counts. Real KQL syntax/runtime validation remains pending.",fontsize=10,color=GREY);save(f,'cloud-identity-monitoring')
