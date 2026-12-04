import json
from datetime import datetime, timezone
from pathlib import Path


LOG_FILE = Path("audit.log")

ALLOWED_EVENTS = {
    "USER_REQUEST_RECEIVED",
    "PII_MASKED",
    "HUMAN_REVIEW_REQUESTED",
    "AI_RESPONSE_GENERATED",
    "GOVERNANCE_CONTROL_TRIGGERED"
}


def log_event(event_type, log_file=LOG_FILE):
    if event_type not in ALLOWED_EVENTS:
        raise ValueError("Unknown event type")

    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type
    }

    with open(log_file, "a", encoding="utf-8") as file:
        file.write(json.dumps(event) + "\n")
