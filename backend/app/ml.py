import pandas as pd
import joblib
from pathlib import Path
from sklearn.ensemble import IsolationForest

MODEL_FILE = Path(__file__).resolve().parent.parent / "model.joblib"
FEATURES = ["logins", "failed", "hour"]
TRAIN_DAYS = 4
ALERT_SCORE = 0.77
WINDOW_COLUMNS = ["user_id", "window", "logins", "failed", "hour"]


def empty_scores():
    return pd.DataFrame(columns=WINDOW_COLUMNS + ["score", "is_anomaly"])


def build_windows(df):

    if df.empty:
        return pd.DataFrame(columns=WINDOW_COLUMNS)

    data = df.copy()

    data["timestamp"] = pd.to_datetime(data["timestamp"])
    data["success"] = data["success"].astype(bool)
    data["fail"] = (~data["success"]).astype(int)
    data["window"] = data["timestamp"].dt.floor("10min")

    windows = data.groupby(["user_id", "window"]).agg(
        logins=("success", "count"),
        failed=("fail", "sum")
    ).reset_index()

    windows["hour"] = windows["window"].dt.hour

    return windows


def split_windows(windows):

    cut = windows["window"].min().normalize() + pd.Timedelta(days=TRAIN_DAYS)

    train = windows[windows["window"] < cut]

    return cut, train


def data_key(train):

    cols = ["user_id", "window"] + FEATURES

    return int(pd.util.hash_pandas_object(train[cols], index=False).sum())


def train_model(df, model_file=MODEL_FILE):

    windows = build_windows(df)

    if windows.empty:
        return {"trained_windows": 0, "message": "No events to train on"}

    cut, train = split_windows(windows)

    if len(train) < 20:
        return {
            "trained_windows": len(train),
            "message": "Not enough data to train"
        }

    model = IsolationForest(n_estimators=200, random_state=42)
    model.fit(train[FEATURES])

    joblib.dump(
        {"model": model, "cut": cut, "key": data_key(train)},
        model_file
    )

    return {
        "trained_windows": len(train),
        "trained_until": str(cut),
        "message": "Model trained"
    }


def score_windows(df, model_file=MODEL_FILE):

    windows = build_windows(df)

    if windows.empty:
        return empty_scores()

    cut, train = split_windows(windows)

    saved = None

    if Path(model_file).exists():
        saved = joblib.load(model_file)

    if saved is None or saved.get("key") != data_key(train):
        train_model(df, model_file)

        if not Path(model_file).exists():
            return empty_scores()

        saved = joblib.load(model_file)

    later = windows[windows["window"] >= saved["cut"]].copy()

    if later.empty:
        return empty_scores()

    later["score"] = -saved["model"].score_samples(later[FEATURES])
    later["is_anomaly"] = later["score"] >= ALERT_SCORE

    return later


def ml_alerts(df, model_file=MODEL_FILE):

    scored = score_windows(df, model_file)

    alerts = []

    flagged = scored[scored["is_anomaly"] == True]

    for _, row in flagged.iterrows():

        logins = int(row["logins"])
        failed = int(row["failed"])
        score = round(float(row["score"]), 2)

        alerts.append({
            "user_id": int(row["user_id"]),
            "window": str(row["window"]),
            "logins": logins,
            "failed": failed,
            "score": score,
            "alert_type": "Anomalous Activity",
            "severity": "High",
            "description": (
                "Unusual login pattern: " + str(logins) + " logins, " +
                str(failed) + " failed in 10 minutes (score " +
                str(score) + ")"
            )
        })

    return alerts
