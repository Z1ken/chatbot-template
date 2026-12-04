import unittest
import json
import tempfile
from pathlib import Path
from app.audit_logger import log_event


class TestAuditLogging(unittest.TestCase):

    def test_required_events(self):
        events = [
            "USER_REQUEST_RECEIVED",
            "PII_MASKED",
            "HUMAN_REVIEW_REQUESTED",
            "AI_RESPONSE_GENERATED",
            "GOVERNANCE_CONTROL_TRIGGERED"
        ]

        with tempfile.TemporaryDirectory() as folder:
            log_file = Path(folder) / "audit.log"

            for event in events:
                log_event(event, log_file)

            records = [
                json.loads(line)
                for line in log_file.read_text(
                    encoding="utf-8"
                ).splitlines()
            ]

            self.assertEqual(
                [record["event_type"] for record in records],
                events
            )

            for record in records:
                self.assertIn("timestamp", record)

    def test_no_sensitive_data(self):
        with tempfile.TemporaryDirectory() as folder:
            log_file = Path(folder) / "audit.log"
            log_event("USER_REQUEST_RECEIVED", log_file)

            record = json.loads(
                log_file.read_text(encoding="utf-8")
            )

            self.assertEqual(
                set(record.keys()),
                {"timestamp", "event_type"}
            )

    def test_invalid_event(self):
        with self.assertRaises(ValueError):
            log_event("INVALID_EVENT")


if __name__ == "__main__":
    unittest.main()
