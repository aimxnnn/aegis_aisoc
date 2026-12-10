from app.generator import generate_auth_events
from app.features import build_features
from app.scorer import calculate_anomaly_score


def test_anomaly_score():

    df = generate_auth_events(days=7, seed=42)

    features = build_features(df)

    result = calculate_anomaly_score(features)

    assert "anomaly_score" in result.columns
    assert "is_anomaly" in result.columns

    assert (result["anomaly_score"] >= 0).all()
