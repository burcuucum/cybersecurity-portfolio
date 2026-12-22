import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from detect import Event, detect, load_events

ROOT = Path(__file__).resolve().parents[1]
RULES = json.loads((ROOT / "rules.json").read_text())
BASE = datetime(2026, 12, 1, tzinfo=timezone.utc)

def event(i, sec, user="alice", host="WS-01", ip="192.0.2.2", action="failed_login"):
    return Event(str(i), BASE + timedelta(seconds=sec), host, user, ip, action)

def ids(events):
    return [a["rule_id"] for a in detect(events, RULES)]

class DetectionTests(unittest.TestCase):
    def test_exact_threshold_and_deduplication(self):
        self.assertEqual(ids([event(i, i*10) for i in range(7)]), ["AUTH-001"])

    def test_below_threshold(self):
        self.assertEqual(ids([event(i, i*10) for i in range(4)]), [])

    def test_window_expiry(self):
        self.assertEqual(ids([event(i, i*301) for i in range(5)]), [])

    def test_window_boundary_inclusive(self):
        self.assertEqual(ids([event(i, i*75) for i in range(5)]), ["AUTH-001"])

    def test_distinct_accounts_not_raw_failures(self):
        self.assertEqual(ids([event(i, i*10, user=f"user{i}") for i in range(4)]), ["AUTH-002"])

    def test_account_case_normalisation(self):
        self.assertEqual(ids([event(i, i*10, user=("Alice" if i%2 else "alice")) for i in range(5)]),
                         ["AUTH-001"])

    def test_success_after_failures_and_reset(self):
        events = [event(i, i*10) for i in range(5)]
        events += [event(6, 60, action="successful_login"), event(7, 70, action="successful_login")]
        alerts = detect(events, RULES)
        self.assertEqual([a["rule_id"] for a in alerts], ["AUTH-001", "AUTH-003"])
        self.assertEqual(alerts[1]["evidence_ids"], ["0","1","2","3","4","6"])

    def test_different_source_success_not_correlated(self):
        events = [event(i, i*10) for i in range(5)] + [event(6, 60, ip="192.0.2.3", action="successful_login")]
        self.assertEqual(ids(events), ["AUTH-001"])

    def test_distinct_hosts_not_correlated_for_brute_force(self):
        self.assertEqual(ids([event(i, i*10, host=f"WS-{i}") for i in range(5)]), [])

    def test_privileged_addition(self):
        self.assertEqual(ids([event(1, 0, action="privileged_group_add")]), ["AUTH-004"])

    def test_rearm_after_expiry(self):
        events = [event(i, i*10) for i in range(5)] + [event(i+5, 400+i*10) for i in range(5)]
        self.assertEqual(ids(events), ["AUTH-001","AUTH-001"])

    def test_bad_input_reports_line(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "broken.jsonl"
            path.write_text("{}\n")
            with self.assertRaisesRegex(ValueError, r"broken.jsonl:1:"):
                load_events(path)

    def test_dataset_exact_alert_counts_and_evidence(self):
        events = load_events(ROOT / "data/auth-events.jsonl")
        alerts = detect(events, RULES)
        self.assertEqual(len(events), 29)
        self.assertEqual([a["rule_id"] for a in alerts],
                         ["AUTH-001", "AUTH-003", "AUTH-004", "AUTH-002", "AUTH-001", "AUTH-003"])
        known = {e.id for e in events}
        self.assertTrue(all(set(a["evidence_ids"]) <= known for a in alerts))

if __name__ == "__main__":
    unittest.main()
