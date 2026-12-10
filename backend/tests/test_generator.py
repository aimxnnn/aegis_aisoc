
from app.generator import generate_auth_events


def test_generate_auth_events():

    df = generate_auth_events(days=7, seed=42)

    assert len(df) == 182

    assert "timestamp" in df.columns
    assert "user_id" in df.columns
    assert "host_id" in df.columns
    assert "source_ip" in df.columns
    assert "location" in df.columns
    assert "success" in df.columns
