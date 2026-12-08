import pandas as pd


def correlate_alerts(alerts):

    incidents = []

    if alerts.empty:
        return pd.DataFrame(incidents)

    # Group alerts by user
    grouped = alerts.groupby("user_id")

    for user, group in grouped:

        incident = {
            "user_id": user,
            "title": "Suspicious Login Activity",
            "description": (
                str(len(group)) +
                " security alerts detected for this user"
            ),
            "severity": "High",
            "status": "open",
            "alert_count": len(group)
        }

        incidents.append(incident)

    return pd.DataFrame(incidents)

