from app.generator import generate_auth_events
from app.features import build_features


def test_build_features():

    df = generate_auth_events(days=7, seed=42)

    features = build_features(df)

    # Check whether features were generated
    assert len(features) == 5

    # Check required columns
    assert "user_id" in features.columns
    assert "total_logins" in features.columns
    assert "failed_logins" in features.columns
    assert "unique_ips" in features.columns
    assert "failed_login_percentage" in features.columns

    # Check that login counts are positive
    assert (features["total_logins"] > 0).all()
