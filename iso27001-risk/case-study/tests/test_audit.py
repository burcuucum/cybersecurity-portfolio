import unittest, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import audit_exercise as a
class ExerciseTests(unittest.TestCase):
    def test_reference_integrity(self):
        risks,controls=a.check_reference_data()
        self.assertEqual(len(risks),12)
        self.assertEqual(len(controls),93)
        self.assertEqual(sum(c['applicability']=='Undecided' for c in controls.values()),70)
    def test_expected_record_exceptions(self):
        records=[(x['test'],x['record_id']) for x in a.evaluate()]
        self.assertEqual(len(records),9)
        self.assertEqual(records.count(('AC-01','U02')),2)
        self.assertIn(('BC-01','BK03'),records)
        self.assertNotIn(('AC-02','U05'),records) # expired but inactive
    def test_remediation_not_accepted(self):
        self.assertTrue(all(x['status'].startswith('Open') for x in a.evaluate()))
if __name__=='__main__': unittest.main()
