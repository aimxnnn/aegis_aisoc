
import pandas as pd

from app.correlator import correlate_alerts


def test_correlate_alerts():

    alerts = pd.DataFrame([
        {
            "user_id": "user1",
            "alert_type": "Credential Attack",
            "severity": "High"
        },
        {
            "user_id": "user1",
            "alert_type": "Suspicious IP",
            "severity": "High"
        },
        {
            "user_id": "user2",
            "alert_type": "Credential Attack",
            "severity": "High"
        }
    ])

    incidents = correlate_alerts(alerts)

    assert len(incidents) == 2

    assert "user_id" in incidents.columns
    assert "title" in incidents.columns
    assert "severity" in incidents.columns
    assert "alert_count" in incidents.columns

    user1 = incidents[incidents["user_id"] == "user1"]

    assert user1.iloc[0]["alert_count"] == 2
