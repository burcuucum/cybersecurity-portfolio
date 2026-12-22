import unittest
from pathlib import Path
from timeline import timeline
class TimelineTests(unittest.TestCase):
    def test_timeline_excludes_unrelated_activity(self):
        rows = timeline(Path(__file__).parent / "evidence/events.csv", "WS-03", "a.reed")
        self.assertEqual([r["event_id"] for r in rows], ["IR01","IR02","IR03","IR04","IR05","IR06","IR08"])
    def test_no_matches(self):
        self.assertEqual(timeline(Path(__file__).parent / "evidence/events.csv", "NONE", "nobody"), [])
if __name__ == "__main__":
    unittest.main()
