
from app.generator import generate_auth_events
from app.rules import detect_brute_force


def test_detect_brute_force():

    df = generate_auth_events(days=7, seed=42)

    alerts = detect_brute_force(df)

    # At least one brute-force alert should be detected
    assert len(alerts) >= 1

    # Check alert details
    attack_alert = alerts[0]

    assert attack_alert["alert_type"] == "Brute Force Attack"
    assert attack_alert["severity"] == "High"
    assert attack_alert["failed_attempts"] >= 10

