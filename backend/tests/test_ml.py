import joblib
import pandas as pd
import pytest
from pathlib import Path

from app.ml import build_windows, train_model, score_windows, ml_alerts

EXCEL = Path(__file__).resolve().parents[2] / "data" / "auth_events_1000_rows.xlsx"


def make_events(days=6):

    rows = []
    n = 0

    for day in range(1, days + 1):
        for user in range(1, 6):
            for k in range(4):
                hour = 8 + (user * 3 + day + k * 2) % 10
                count = 1 + (user + k) % 3
                bad = (user + day + k) % 7 == 0

                for j in range(count):
                    n = n + 1
                    rows.append({
                        "id": n,
                        "timestamp": "2026-12-0" + str(day) + " " + str(hour).zfill(2) + ":0" + str(j) + ":00",
                        "user_id": user,
                        "host_id": user,
                        "source_ip": "10.0.1." + str(user),
                        "location": "Bengaluru",
                        "success": not (bad and j == 0)
                    })

    return rows


def add_attack(rows):

    for i in range(20):
        rows.append({
            "id": 1000 + i,
            "timestamp": "2026-12-05 03:00:" + str(i).zfill(2),
            "user_id": 1,
            "host_id": 1,
            "source_ip": "185.220.101.47",
            "location": "Moscow",
            "success": i == 19
        })

    return rows


def test_build_windows():

    df = pd.DataFrame(add_attack(make_events()))

    windows = build_windows(df)

    attack = windows[windows["hour"] == 3]

    assert len(attack) == 1
    assert int(attack.iloc[0]["logins"]) == 20
    assert int(attack.iloc[0]["failed"]) == 19


def test_train_needs_data(tmp_path):

    result = train_model(pd.DataFrame(), tmp_path / "m.joblib")

    assert result["trained_windows"] == 0


def test_train_saves_model(tmp_path):

    df = pd.DataFrame(make_events())
    model_file = tmp_path / "m.joblib"

    result = train_model(df, model_file)

    assert result["message"] == "Model trained"
    assert result["trained_windows"] > 20
    assert model_file.exists()


def test_only_later_windows_are_scored(tmp_path):

    df = pd.DataFrame(add_attack(make_events()))

    scored = score_windows(df, tmp_path / "m.joblib")

    assert len(scored) > 0
    assert scored["window"].min() >= pd.Timestamp("2026-12-05")
    assert "score" in scored.columns
    assert "is_anomaly" in scored.columns


def test_retrains_when_training_data_changes(tmp_path):

    model_file = tmp_path / "m.joblib"
    rows = make_events()

    score_windows(pd.DataFrame(rows), model_file)
    first = joblib.load(model_file)["key"]

    score_windows(pd.DataFrame(rows[10:]), model_file)
    second = joblib.load(model_file)["key"]

    assert first != second


def test_keeps_model_when_only_new_events_arrive(tmp_path):

    model_file = tmp_path / "m.joblib"

    score_windows(pd.DataFrame(make_events(6)), model_file)
    first = joblib.load(model_file)["key"]

    score_windows(pd.DataFrame(make_events(7)), model_file)
    second = joblib.load(model_file)["key"]

    assert first == second


def test_old_model_file_is_replaced(tmp_path):

    model_file = tmp_path / "m.joblib"

    joblib.dump({"model": None, "cut": pd.Timestamp("2026-12-05")}, model_file)

    score_windows(pd.DataFrame(make_events()), model_file)

    assert "key" in joblib.load(model_file)


def test_no_alerts_without_events(tmp_path):

    assert ml_alerts(pd.DataFrame(), tmp_path / "m.joblib") == []


@pytest.mark.skipif(not EXCEL.exists(), reason="dataset not found")
def test_real_dataset(tmp_path):

    df = pd.read_excel(EXCEL)

    alerts = ml_alerts(df, tmp_path / "m.joblib")

    users = sorted([a["user_id"] for a in alerts])

    assert users == [1, 8]
