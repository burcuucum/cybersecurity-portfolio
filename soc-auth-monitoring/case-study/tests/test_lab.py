import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import local_auth_lab as lab
class AuthLabTests(unittest.TestCase):
    def test_sql_grouping_and_timestamp(self):
        events=[{'event_id':f'A{i:02}','timestamp':f'2026-12-01T12:00:{i:02}+00:00','source_ip':'127.0.0.2','account':'demo','result':'failure' if i<5 else 'success'} for i in range(6)]
        truth={'127.0.0.2':{'expected_escalate':True}}
        result=lab.analyse(events,truth)
        self.assertEqual(result['baseline_metrics']['tp'],1)
        self.assertEqual(len(result['successful_after_failure']),1)
        self.assertEqual(result['alternative_threshold_metrics']['fn'],1)
    def test_expired_failures_excluded(self):
        events=[{'event_id':f'A{i:02}','timestamp':f'2026-12-01T12:00:{i:02}+00:00','source_ip':'127.0.0.2','account':'demo','result':'failure'} for i in range(5)]
        events.append({'event_id':'AS','timestamp':'2026-12-01T12:20:00+00:00','source_ip':'127.0.0.2','account':'demo','result':'success'})
        self.assertEqual(lab.analyse(events,{'127.0.0.2':{'expected_escalate':False}})['baseline_metrics']['tn'],1)
if __name__=='__main__':unittest.main()
