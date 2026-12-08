
from app.generator import generate_auth_events
from app.rules import detect_brute_force
from app.correlator import create_incidents


def test_create_incidents():

    df = generate_auth_events(days=7, seed=42)

    alerts = detect_brute_force(df)

    incidents = create_incidents(alerts)

    # Check that incidents were created
    assert len(incidents) >= 1

    # Check incident details
    incident = incidents[0]

    assert incident["incident_type"] == "Credential Attack"
    assert incident["severity"] == "High"
    assert incident["status"] == "Open"
    assert incident["total_alerts"] >= 1

