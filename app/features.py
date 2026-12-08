
import pandas as pd


def build_auth_features(df):

    # Group login events by user
    features = df.groupby("user_id").agg(

        total_logins=("success", "count"),

        failed_logins=("success", lambda x: (~x).sum()),

        successful_logins=("success", "sum"),

        unique_ips=("source_ip", "nunique"),

        unique_locations=("location", "nunique"),

        unique_hosts=("host_id", "nunique")

    ).reset_index()

    # Calculate failure rate
    features["failure_rate"] = (
        features["failed_logins"] / features["total_logins"]
    )

    return features

