from app.generator import generate_auth_events
from app.features import build_features
from app.scorer import calculate_anomaly_score


def test_anomaly_score():

    df = generate_auth_events(days=7, seed=42)

    features = build_features(df)

    result = calculate_anomaly_score(features)

    # Check anomaly score column
    assert "anomaly_score" in result.columns

    # Check anomaly classification
    assert "is_anomaly" in result.columns

    # Check that scores are not negative
    assert (result["anomaly_score"] >= 0).all()
