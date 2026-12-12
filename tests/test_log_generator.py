import sys
import unittest
from pathlib import Path

# Import the log generator
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from generate_logs import generate_events


class TestSecurityLogs(unittest.TestCase):

    def setUp(self):
        self.events = generate_events()

    def test_event_count(self):
        self.assertEqual(len(self.events), 4)

    def test_required_security_events(self):
        event_types = [event["event_type"] for event in self.events]

        self.assertIn("login_success", event_types)
        self.assertIn("login_failure", event_types)
        self.assertIn("repeated_login_failures", event_types)
        self.assertIn("idor_probe", event_types)

    def test_all_events_have_timestamps(self):
        for event in self.events:
            self.assertIn("timestamp", event)
            self.assertTrue(event["timestamp"])


if __name__ == "__main__":
    unittest.main()
