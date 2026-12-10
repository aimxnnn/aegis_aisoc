
import pandas as pd
import numpy as np


def calculate_anomaly_score(features):

    data = features.copy()

    required_columns = [
        "failed_login_percentage",
        "unique_ips"
    ]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(column + " column is missing")

    # Handle empty data
    if data.empty:
        data["failed_score"] = pd.Series(dtype=float)
        data["ip_score"] = pd.Series(dtype=float)
        data["anomaly_score"] = pd.Series(dtype=float)
        data["is_anomaly"] = pd.Series(dtype=bool)

        return data

    # Calculate average and standard deviation
    mean_failed = data["failed_login_percentage"].mean()
    std_failed = data["failed_login_percentage"].std()

    mean_ips = data["unique_ips"].mean()
    std_ips = data["unique_ips"].std()

    # Avoid division by zero
    if pd.isna(std_failed) or std_failed == 0:
        std_failed = 1

    if pd.isna(std_ips) or std_ips == 0:
        std_ips = 1

    # Calculate unusual behaviour scores
    data["failed_score"] = (
        data["failed_login_percentage"] - mean_failed
    ) / std_failed

    data["ip_score"] = (
        data["unique_ips"] - mean_ips
    ) / std_ips

    # Calculate final anomaly score
    data["anomaly_score"] = (
        np.maximum(data["failed_score"], 0) +
        np.maximum(data["ip_score"], 0)
    )

    # Classify suspicious users
    data["is_anomaly"] = data["anomaly_score"] > 2

    return data
