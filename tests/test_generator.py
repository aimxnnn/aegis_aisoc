
from app.generator import generate_auth_events


def test_generate_auth_events():
    df = generate_auth_events(days=7, seed=42)

    # Check total number of events
    assert len(df) == 190

    # Check required columns
    assert "timestamp" in df.columns
    assert "user_id" in df.columns
    assert "host_id" in df.columns
    assert "source_ip" in df.columns
    assert "location" in df.columns
    assert "success" in df.columns


def test_brute_force_events():
    df = generate_auth_events(days=7, seed=42)

    attack_events = df[df["source_ip"] == "203.0.113.50"]

    # Check that 15 attack events were generated
    assert len(attack_events) == 15

    # All attack attempts should fail
    assert attack_events["success"].eq(False).all()

    # All attempts should target user1
    assert attack_events["user_id"].eq("user1").all()

