import pandas as pd


def detect_brute_force(df):

    alerts = []

    required_columns = [
        "timestamp", "user_id", "host_id",
        "source_ip", "location", "success"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(column + " column is missing")

    if df.empty:
        return alerts

    data = df.copy()

    data["timestamp"] = pd.to_datetime(data["timestamp"])
    data = data.sort_values("timestamp")

    for user, group in data.groupby("user_id"):

        group = group.sort_values("timestamp")

        # Use previous successful logins to establish usual behaviour
        successful_events = group[group["success"] == True]

        if successful_events.empty:
            continue

        for index, event in successful_events.iterrows():

            previous_events = group[
                (group["timestamp"] < event["timestamp"]) &
                (group["timestamp"] >= event["timestamp"] - pd.Timedelta(minutes=1))
            ]

            failed_events = previous_events[
                previous_events["success"] == False
            ]

            if len(failed_events) <= 5:
                continue

            # Find the user's usual location and device
            earlier_successful = successful_events[
                successful_events["timestamp"] < event["timestamp"]
            ]

            if earlier_successful.empty:
                continue

            usual_location = earlier_successful["location"].mode().iloc[0]
            usual_host = earlier_successful["host_id"].mode().iloc[0]

            different_location = event["location"] != usual_location
            different_host = event["host_id"] != usual_host

            if different_location and different_host:

                alerts.append({
                    "user_id": user,
                    "source_ip": event["source_ip"],
                    "host_id": event["host_id"],
                    "location": event["location"],
                    "failed_attempts": int(len(failed_events)),
                    "alert_type": "Suspicious Login After Brute Force",
                    "severity": "High",
                    "description": (
                        "Successful login after more than 5 failed "
                        "attempts within 1 minute from a different "
                        "location and device."
                    )
                })

    return alerts


def detect_unusual_location(df):

    alerts = []

    if df.empty:
        return alerts

    for user, group in df.groupby("user_id"):

        group = group.sort_values("timestamp")

        successful_events = group[group["success"] == True]

        if len(successful_events) < 2:
            continue

        usual_location = successful_events["location"].mode().iloc[0]

        latest_event = successful_events.iloc[-1]

        if latest_event["location"] != usual_location:

            alerts.append({
                "user_id": user,
                "location": latest_event["location"],
                "alert_type": "Unusual Location",
                "severity": "Medium",
                "description": "Login from an unusual location"
            })

    return alerts


def detect_multiple_hosts(df):

    alerts = []

    if df.empty:
        return alerts

    for user, group in df.groupby("user_id"):

        successful_events = group[group["success"] == True]

        if successful_events["host_id"].nunique() >= 4:

            alerts.append({
                "user_id": user,
                "hosts": int(successful_events["host_id"].nunique()),
                "alert_type": "Multiple Devices",
                "severity": "Medium",
                "description": "User logged in from multiple devices"
            })

    return alerts


def detect_multiple_ips(df):

    alerts = []

    if df.empty:
        return alerts

    for user, group in df.groupby("user_id"):

        successful_events = group[group["success"] == True]

        if successful_events["source_ip"].nunique() >= 3:

            alerts.append({
                "user_id": user,
                "unique_ips": int(successful_events["source_ip"].nunique()),
                "alert_type": "Multiple IP Addresses",
                "severity": "Medium",
                "description": "User logged in from multiple IP addresses"
            })

    return alerts
