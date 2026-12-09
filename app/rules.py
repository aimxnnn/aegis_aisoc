
def detect_brute_force(df):
    alerts = []

    grouped = df.groupby(["user_id", "source_ip"])

    for (user, ip), group in grouped:
        failed_attempts = (~group["success"]).sum()

        if failed_attempts >= 6:
            alerts.append({
                "user_id": user,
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

        if locations >= 3:
            alerts.append({
                "user_id": user,
                "locations": int(locations),
                "alert_type": "Unusual Location",
                "severity": "Medium"
            })

    return alerts


def detect_multiple_hosts(df):
    alerts = []

    for user, group in df.groupby("user_id"):
        hosts = group["host_id"].nunique()

        if hosts >= 4:
            alerts.append({
                "user_id": user,
                "hosts": int(hosts),
                "alert_type": "Multiple Devices",
                "severity": "Medium"
            })

    return alerts


def detect_multiple_ips(df):
    alerts = []

    for user, group in df.groupby("user_id"):
        ips = group["source_ip"].nunique()

        if ips >= 3:
            alerts.append({
                "user_id": user,
                "unique_ips": int(ips),
                "alert_type": "Multiple IP Addresses",
                "severity": "Medium"
            })

    return alerts
