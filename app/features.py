
import pandas as pd
import numpy as np


def build_features(df):

    # Create a copy of the original dataset
    data = df.copy()

    # Convert timestamps into datetime format
    data["timestamp"] = pd.to_datetime(data["timestamp"])

    # Convert successful and failed logins into numbers
    data["failed_login"] = np.where(
        data["success"] == False, 1, 0
    )

    # Extract login hour
    data["login_hour"] = data["timestamp"].dt.hour

    # Extract day of the week
    data["login_day"] = data["timestamp"].dt.dayofweek

    # Group events by user
    features = data.groupby("user_id").agg(
        total_logins=("success", "count"),
        failed_logins=("failed_login", "sum"),
        unique_ips=("source_ip", "nunique"),
        unique_locations=("location", "nunique"),
        unique_hosts=("host_id", "nunique"),
        average_login_hour=("login_hour", "mean")
    ).reset_index()

    # Calculate failed login percentage
    features["failed_login_percentage"] = (
        features["failed_logins"] /
        features["total_logins"]
    ) * 100

    return features
