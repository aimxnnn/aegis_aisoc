
def detect_brute_force(df):
    alerts = []

    grouped = df.groupby(["user_id", "source_ip"])

    for (user, ip), group in grouped:
        failed_attempts = (~group["success"]).sum()

        if failed_attempts >= 10:
            alerts.append({
                "user_id": int(user),
                "source_ip": ip,
                "failed_attempts": int(failed_attempts),
                "alert_type": "Brute Force Attack",
                "severity": "High"
            })

    return alerts


def detect_unusual_location(df):
    alerts = []

    for user, group in df.groupby("user_id"):
        locations = group["location"].nunique()

        if locations > 1:
            alerts.append({
                "user_id": int(user),
                "locations": int(locations),
                "alert_type": "Unusual Location",
                "severity": "Medium"
            })

    return alerts


def detect_multiple_hosts(df):
    alerts = []

    for user, group in df.groupby("user_id"):
        hosts = group["host_id"].nunique()

        if hosts > 1:
            alerts.append({
                "user_id": int(user),
                "hosts": int(hosts),
                "alert_type": "Multiple Devices",
                "severity": "Medium"
            })

    return alerts


def detect_multiple_ips(df):
    alerts = []

    for user, group in df.groupby("user_id"):
        ips = group["source_ip"].nunique()

        if ips > 1:
            alerts.append({
                "user_id": int(user),
                "unique_ips": int(ips),
                "alert_type": "Multiple IP Addresses",
                "severity": "Medium"
            })

    return alerts
