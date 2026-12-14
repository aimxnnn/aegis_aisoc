import pandas as pd
from app.kmeans_model import detect_kmeans_anomalies


def test_kmeans_anomaly_detection():

    features = pd.DataFrame({
        "user_id": [1, 2, 3, 4, 5, 6],
        "total_logins": [10, 12, 11, 15, 13, 100],
        "failed_logins": [1, 2, 1, 3, 2, 80],
        "unique_ips": [1, 2, 1, 2, 2, 20],
        "unique_locations": [1, 1, 1, 2, 1, 15],
        "unique_hosts": [1, 2, 1, 2, 2, 10],
        "average_login_hour": [9, 10, 9, 11, 10, 3],
        "failed_login_percentage": [10, 16, 9, 20, 15, 80]
    })

    result = detect_kmeans_anomalies(features)

    assert len(result) == 6
    assert "cluster" in result.columns
    assert "anomaly_score" in result.columns
    assert "is_anomaly" in result.columns 