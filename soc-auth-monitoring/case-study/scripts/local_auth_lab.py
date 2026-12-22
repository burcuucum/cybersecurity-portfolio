"""Run a self-contained HTTP sign-in lab on loopback and analyse its actual application logs.

No real accounts/passwords, external targets, OS logs or SIEM are used. Only this
script's own ephemeral server is contacted. The server never binds externally.
"""
from collections import Counter
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from http.client import HTTPConnection
from pathlib import Path
import json, sqlite3, threading, secrets, hashlib, csv, platform
ROOT=Path(__file__).resolve().parents[1]
E=ROOT/'evidence'
R=ROOT/'reports'
def now(): return datetime.now(timezone.utc).isoformat()
def run():
    events=[]; lock=threading.Lock()
    users={f'demo{i:02}' for i in range(1,41)}
    lab_secret=secrets.token_hex(8) # never recorded; disposable value
    class Handler(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_POST(self):
            if self.path!='/signin': self.send_error(404); return
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=512: self.send_error(400); return
            try:
                req=json.loads(self.rfile.read(size))
                user=req['account']
                if user not in users: raise ValueError
                ok=secrets.compare_digest(req['password'],lab_secret)
            except (ValueError,KeyError,TypeError):
                self.send_error(400); return
            with lock:
                events.append({'event_id':f'L{len(events)+1:04}','timestamp':now(),
                    'source_ip':self.client_address[0],'account':user,'result':'success' if ok else 'failure',
                    'http_status':200 if ok else 401,'service':'local-demo-auth'})
            self.send_response(200 if ok else 401);self.end_headers();self.wfile.write(b'accepted' if ok else b'denied')
    class Server(ThreadingHTTPServer): daemon_threads=True
    with Server(('127.0.0.1',0),Handler) as server:
        thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
        port=server.server_address[1]
        truth={}
        def call(ip,account,ok):
            conn=HTTPConnection('127.0.0.1',port,source_address=(ip,0),timeout=5)
            body=json.dumps({'account':account,'password':lab_secret if ok else 'invalid-demo-only'})
            conn.request('POST','/signin',body=body,headers={'Content-Type':'application/json'})
            res=conn.getresponse();res.read();conn.close()
            assert res.status==(200 if ok else 401)
        try:
            # Actual requests from distinct loopback addresses, not external users.
            for i in range(1,41):
                ip=f'127.0.0.{20+i}'
                truth[ip]={'scenario':'normal','expected_escalate':False}
                call(ip,f'demo{i:02}',True)
                if i%4==0: call(ip,f'demo{i:02}',False);call(ip,f'demo{i:02}',True)
            truth['127.0.0.2']={'scenario':'repeated failure then success (exercise)','expected_escalate':True}
            for _ in range(7):call('127.0.0.2','demo01',False)
            call('127.0.0.2','demo01',True)
            truth['127.0.0.3']={'scenario':'multi-account failures (exercise)','expected_escalate':True}
            for i in range(2,8):call('127.0.0.3',f'demo{i:02}',False)
            truth['127.0.0.4']={'scenario':'legitimate repeated typo (exercise)','expected_escalate':False}
            for _ in range(5):call('127.0.0.4','demo08',False)
            call('127.0.0.4','demo08',True)
        finally:
            server.shutdown();thread.join()
    path=E/'application-auth.jsonl';path.write_text(''.join(json.dumps(e)+'\n' for e in events))
    (E/'scenario-labels.json').write_text(json.dumps(truth,indent=2)+'\n')
    result=analyse(events,truth)
    result['capture']={'scope':'Own loopback HTTP service; actual local requests and application logs; no Windows/Linux OS or SIEM ingestion',
        'captured_events':len(events),'log_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
        'runtime':platform.python_version(),'first_utc':events[0]['timestamp'],'last_utc':events[-1]['timestamp']}
    (R/'detection-assessment.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return result

def analyse(events,truth):
    """Use SQLite SQL for failed attempts and distinct accounts, bounded to observed 10-minute window."""
    conn=sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE auth(event_id TEXT PRIMARY KEY, ts TEXT, ip TEXT, account TEXT, result TEXT)')
    conn.executemany('INSERT INTO auth VALUES (?,?,?,?,?)',[(e['event_id'],e['timestamp'],e['source_ip'],e['account'],e['result']) for e in events])
    end=max(e['timestamp'] for e in events)
    # ISO timestamps UTC; datetime subtraction via julianday. Window inclusive.
    one=conn.execute("""SELECT ip,account,COUNT(*) FROM auth WHERE result='failure'
      AND julianday(ts) BETWEEN julianday(?) - 10.0/1440 AND julianday(?)
      GROUP BY ip,account HAVING COUNT(*)>=5 ORDER BY ip,account""",(end,end)).fetchall()
    many=conn.execute("""SELECT ip,COUNT(DISTINCT account) FROM auth WHERE result='failure'
      AND julianday(ts) BETWEEN julianday(?) - 10.0/1440 AND julianday(?)
      GROUP BY ip HAVING COUNT(DISTINCT account)>=4 ORDER BY ip""",(end,end)).fetchall()
    success=conn.execute("""SELECT s.ip,s.account,s.event_id,COUNT(f.event_id)
      FROM auth s JOIN auth f ON f.ip=s.ip AND f.account=s.account AND f.result='failure' AND f.ts<s.ts
      AND julianday(f.ts)>=julianday(s.ts)-10.0/1440
      WHERE s.result='success'
      AND julianday(s.ts) BETWEEN julianday(?) - 10.0/1440 AND julianday(?)
      GROUP BY s.ip,s.account,s.event_id HAVING COUNT(f.event_id)>=5 ORDER BY s.ip,s.event_id""",(end,end)).fetchall()
    # Group results into a case per source, not false-precision per alert. Evaluate baseline only.
    alerts=set([x[0] for x in one]+[x[0] for x in many]+[x[0] for x in success])
    def metrics(candidates):
        tp=sum(ip in candidates and t['expected_escalate'] for ip,t in truth.items())
        fp=sum(ip in candidates and not t['expected_escalate'] for ip,t in truth.items())
        fn=sum(ip not in candidates and t['expected_escalate'] for ip,t in truth.items())
        tn=sum(ip not in candidates and not t['expected_escalate'] for ip,t in truth.items())
        return {'tp':tp,'fp':fp,'fn':fn,'tn':tn,'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None}
    # Alternative policy thresholds: demonstrate explicitly overfitting to the exercise and retain for discussion only.
    tuned={x[0] for x in one if x[2]>=7}|{x[0] for x in many}|{x[0] for x in success if x[3]>=7}
    conn.close()
    return {'scope':'Synthetic scenario labels for actual local application events, evaluated by source; not production accuracy',
        'events':len(events),'results_by_status':dict(Counter(e['result'] for e in events)),
        'single_account_failures':one,'multiple_account_failures':many,'successful_after_failure':success,
        'baseline_alert_sources':sorted(alerts),'baseline_metrics':metrics(alerts),
        'alternative_threshold_alert_sources':sorted(tuned),'alternative_threshold_metrics':metrics(tuned),
        'warning':'Alternative 7-failure policy is evaluated on the same tiny authored exercise, not independent validation. Do not deploy or conclude it generalises.'}

if __name__=='__main__':run()
