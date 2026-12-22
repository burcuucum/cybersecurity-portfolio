import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import assess_ot as a
class OTTests(unittest.TestCase):
    def test_cross_references(self):
        result=a.assess()
        self.assertEqual((result['assets'],result['risks'],result['bia_services']),(10,10,6))
    def test_hold_until_all_approved(self):
        rec={k:'yes' for k in ('safety_ok','quality_ok','engineering_ok','recovery_verified')}
        self.assertTrue(a.restart_gate(rec))
        for k in rec:
            self.assertFalse(a.restart_gate({**rec,k:'no'}))
    def test_catchup_and_costs(self):
        self.assertEqual(a.impact(8),(9600,2880))
        self.assertEqual(a.impact(8,catchup=.5,recovery=100,scrap=200),(4800,1740))
        self.assertEqual(a.impact(0),(0,0))
        with self.assertRaises(ValueError): a.impact(8,catchup=1.1)
    def test_vendor_exception(self):
        result=a.assess()['vendor_results']
        self.assertEqual(result[0]['exceptions'],'')
        self.assertIn('late revocation',result[1]['exceptions'])
        self.assertIn('not approved',result[2]['exceptions'])
if __name__=='__main__': unittest.main()
