
import pandas as pd


def correlate_alerts(alerts):

    incidents = []

    if alerts.empty:
        return pd.DataFrame(incidents)

    grouped = alerts.groupby("user_id")

    for user, group in grouped:

        if "High" in group["severity"].values:
            severity = "High"
        elif "Medium" in group["severity"].values:
            severity = "Medium"
        else:
            severity = "Low"

        incident = {
            "user_id": user,
            "title": "Suspicious Login Activity",
            "description": (
                str(len(group)) +
                " security alerts detected for this user"
            ),
            "severity": severity,
            "status": "open",
            "alert_count": len(group)
        }

        incidents.append(incident)

    return pd.DataFrame(incidents)
