from app.generator import generate_auth_events
from app.rules import detect_credential_attack

def test_credential_attack_detection():

    df = generate_auth_events(days=7, seed=42)

    alerts = detect_credential_attack(df)

    # Check that at least one alert was detected
    assert len(alerts) >= 1

    # Check alert type
    assert "Credential Attack" in alerts["alert_type"].values

    # Check severity
    assert "High" in alerts["severity"].values
