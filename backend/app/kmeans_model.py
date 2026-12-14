import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def detect_kmeans_anomalies(features):

    # Select numerical features for clustering
    columns = [
        "total_logins",
        "failed_logins",
        "unique_ips",
        "unique_locations",
        "unique_hosts",
        "average_login_hour",
        "failed_login_percentage"
    ]

    X = features[columns].copy()

    # Scale the data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Create and train K-Means model
    model = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(X_scaled)

    # Calculate distance from each user's cluster centre
    distances = model.transform(X_scaled).min(axis=1)

    # Flag users with unusually large distances
    threshold = pd.Series(distances).quantile(0.95)

    results = features.copy()
    results["cluster"] = clusters
    results["anomaly_score"] = distances
    results["is_anomaly"] = distances > threshold

    return results 