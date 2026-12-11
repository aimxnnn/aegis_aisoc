import pandas as pd

from app.generator import generate_auth_events
from app.rules import detect_brute_force


def test_detect_brute_force():

    df = generate_auth_events(days=7, seed=42)

    alerts = detect_brute_force(df)

    assert len(alerts) >= 1

    attack_alert = alerts[0]

    assert attack_alert["alert_type"] == "Brute Force Attack"
    assert attack_alert["severity"] == "High"
    assert attack_alert["failed_attempts"] >= 6

    assert "user_id" in attack_alert
    assert "location" in attack_alert
    assert "host_id" in attack_alert


def test_brute_force_on_users_usual_host():

    rows = []

    for i in range(3):
        rows.append({
            "id": i, "timestamp": "2026-12-01 09:0" + str(i) + ":00",
            "user_id": 1, "host_id": 1, "source_ip": "10.0.1.11",
            "location": "Bengaluru", "success": True
        })

    for i in range(6):
        rows.append({
            "id": 10 + i, "timestamp": "2026-12-02 03:00:0" + str(i),
            "user_id": 1, "host_id": 1, "source_ip": "185.220.101.47",
            "location": "Moscow", "success": False
        })

    rows.append({
        "id": 20, "timestamp": "2026-12-02 03:00:30",
        "user_id": 1, "host_id": 1, "source_ip": "185.220.101.47",
        "location": "Moscow", "success": True
    })

    alerts = detect_brute_force(pd.DataFrame(rows))

    assert len(alerts) == 1
    assert alerts[0]["location"] == "Moscow"
    assert alerts[0]["failed_attempts"] == 6
