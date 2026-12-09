
def detect_brute_force(df):

    alerts = []

    # Group events by user and source IP
    grouped = df.groupby(["user_id", "source_ip"])

    for (user, ip), group in grouped:

        failed_attempts = (~group["success"]).sum()

        # Check for suspicious login activity
        if failed_attempts >= 10:

            alert = {
                "user_id": user,
                "source_ip": ip,
                "failed_attempts": int(failed_attempts),
                "alert_type": "Brute Force Attack",
                "severity": "High"
            }

            alerts.append(alert)

    return alerts

