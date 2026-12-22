import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import sequence_reference as s
class SequenceTests(unittest.TestCase):
    def test_reference_cases(self):
        for name,(events,n) in s.cases().items():
            with self.subTest(name=name):self.assertEqual(len(s.evaluate(events)),n)
    def test_conflicting_identifier(self):
        a=s.event('duplicate',5);b=s.event('duplicate',6)
        with self.assertRaises(ValueError):s.evaluate([a,b])
if __name__=='__main__':unittest.main()
