import pandas as pd


def detect_credential_attack(df):

    alerts = []

    # Group login events by user and IP address
    grouped = df.groupby(["user_id", "source_ip"])

    for (user, ip), group in grouped:

        # Sort events by timestamp
        group = group.sort_values("timestamp")

        # Count failed login attempts
        failed_attempts = group[group["success"] == False]

        # Check for more than 5 failed attempts
        if len(failed_attempts) >= 5:

            alerts.append({
                "user_id": user,
                "source_ip": ip,
                "alert_type": "Credential Attack",
                "severity": "High",
                "description": "Multiple failed login attempts detected"
            })

    return pd.DataFrame(alerts)
