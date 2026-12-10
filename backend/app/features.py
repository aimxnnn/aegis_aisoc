
import pandas as pd
import numpy as np


def build_features(df):

    required_columns = [
        "timestamp",
        "user_id",
        "host_id",
        "source_ip",
        "location",
        "success"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(column + " column is missing")

    feature_columns = [
        "user_id",
        "total_logins",
        "failed_logins",
        "unique_ips",
        "unique_locations",
        "unique_hosts",
        "average_login_hour",
        "failed_login_percentage"
    ]

    if df.empty:
        return pd.DataFrame(columns=feature_columns)

    data = df.copy()

    # Convert timestamps
    data["timestamp"] = pd.to_datetime(
        data["timestamp"],
        errors="coerce"
    )

    if data["timestamp"].isnull().any():
        raise ValueError("Invalid timestamp found in dataset")

    # Convert success values into Boolean values
    data["success"] = (
        data["success"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({
            "true": True,
            "false": False,
            "1": True,
            "0": False
        })
    )

    if data["success"].isnull().any():
        raise ValueError("Invalid success value found in dataset")

    # Identify failed logins
    data["failed_login"] = np.where(
        data["success"] == False,
        1,
        0
    )

    # Extract login hour
    data["login_hour"] = data["timestamp"].dt.hour

    # Extract login day
    data["login_day"] = data["timestamp"].dt.dayofweek

    # Calculate user features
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
