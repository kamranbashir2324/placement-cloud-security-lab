import json
from datetime import datetime, timezone
from pathlib import Path


LOG_DIR = Path("sample-logs")
LOG_FILE = LOG_DIR / "security-events.json"


def generate_events():
    events = [
        {
            "event_type": "login_success",
            "username": "test_user",
            "source_ip": "192.0.2.10",
            "severity": "low",
            "status": "success",
            "message": "User logged in successfully"
        },
        {
            "event_type": "login_failure",
            "username": "test_user",
            "source_ip": "198.51.100.20",
            "severity": "medium",
            "status": "failed",
            "message": "Invalid login credentials"
        },
        {
            "event_type": "repeated_login_failures",
            "username": "admin_test",
            "source_ip": "203.0.113.15",
            "severity": "high",
            "status": "blocked",
            "message": "Multiple failed login attempts detected"
        },
        {
            "event_type": "idor_probe",
            "username": "test_user",
            "source_ip": "192.0.2.25",
            "severity": "high",
            "status": "denied",
            "message": "Unauthorized access to another user's resource"
        }
    ]

    for event in events:
        event["timestamp"] = datetime.now(timezone.utc).isoformat()

    return events


def main():
    LOG_DIR.mkdir(exist_ok=True)

    events = generate_events()

    with LOG_FILE.open("w") as file:
        json.dump(events, file, indent=4)

    print(f"Generated {len(events)} synthetic security events.")
    print(f"Log file: {LOG_FILE}")


if __name__ == "__main__":
    main()
