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
