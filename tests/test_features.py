
from app.generator import generate_auth_events
from app.features import build_auth_features


def test_build_auth_features():

    df = generate_auth_events(days=7, seed=42)

    features = build_auth_features(df)

    # Check that features were created
    assert len(features) == 5

    # Check required columns
    assert "total_logins" in features.columns
    assert "failed_logins" in features.columns
    assert "successful_logins" in features.columns
    assert "failure_rate" in features.columns

    # Failure rate must be between 0 and 1
    assert (features["failure_rate"] >= 0).all()
    assert (features["failure_rate"] <= 1).all()
