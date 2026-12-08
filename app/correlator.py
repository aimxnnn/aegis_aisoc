
def create_incidents(alerts):

    incidents = []

    # Group alerts by user
    grouped_alerts = {}

    for alert in alerts:

        user = alert["user_id"]

        if user not in grouped_alerts:
            grouped_alerts[user] = []

        grouped_alerts[user].append(alert)

    # Create one incident for each user
    for user, user_alerts in grouped_alerts.items():

        incident = {
            "user_id": user,
            "incident_type": "Credential Attack",
            "total_alerts": len(user_alerts),
            "severity": "High",
            "status": "Open",
            "alerts": user_alerts
        }

        incidents.append(incident)

    return incidents

