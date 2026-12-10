
import pandas as pd


def correlate_alerts(alerts):

    incident_columns = [
        "user_id",
        "title",
        "description",
        "severity",
        "status",
        "alert_count"
    ]

    incidents = []

    if alerts.empty:
        return pd.DataFrame(columns=incident_columns)

    required_columns = ["user_id", "severity", "alert_type"]

    for column in required_columns:
        if column not in alerts.columns:
            raise ValueError(column + " column is missing")

    data = alerts.copy()

    # Standardize severity values
    data["severity"] = (
        data["severity"]
        .astype(str)
        .str.strip()
        .str.capitalize()
    )

    valid_severities = ["High", "Medium", "Low"]

    if not data["severity"].isin(valid_severities).all():
        raise ValueError("Invalid severity found in alerts")

    # Group alerts by user
    grouped = data.groupby("user_id")

    for user, group in grouped:

        # Determine highest severity
        if "High" in group["severity"].values:
            severity = "High"

        elif "Medium" in group["severity"].values:
            severity = "Medium"

        else:
            severity = "Low"

        alert_count = len(group)

        alert_types = group["alert_type"].unique()

        description = (
            str(alert_count) +
            " security alerts detected for this user: " +
            ", ".join(alert_types)
        )

        incident = {
            "user_id": user,
            "title": "Suspicious Security Activity",
            "description": description,
            "severity": severity,
            "status": "open",
            "alert_count": alert_count
        }

        incidents.append(incident)

    return pd.DataFrame(incidents)
