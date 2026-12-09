
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import pandas as pd

from app.database import Base, engine, get_db
from app.tables import AuthEvent, Alert, Incident
from app.features import build_features
from app.rules import (
    detect_brute_force,
    detect_unusual_location,
    detect_multiple_hosts,
    detect_multiple_ips
)
from app.scorer import calculate_anomaly_score
from app.correlator import correlate_alerts
from app.analyst import analyze_incident
from app.policy import check_policy

app = FastAPI(title="AI SOC Backend")

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Welcome to AI SOC Backend"}


@app.get("/health")
def health_check():
    return {"status": "running"}


@app.get("/events")
def get_events(db: Session = Depends(get_db)):
    events = db.query(AuthEvent).all()
    return [
        {
            "id": e.id,
            "timestamp": e.timestamp,
            "user_id": e.user_id,
            "host_id": e.host_id,
            "source_ip": e.source_ip,
            "location": e.location,
            "success": e.success
        }
        for e in events
    ]


def load_events(db):
    rows = db.query(AuthEvent).all()
    return pd.DataFrame([
        {
            "timestamp": e.timestamp,
            "user_id": e.user_id,
            "host_id": e.host_id,
            "source_ip": e.source_ip,
            "location": e.location,
            "success": e.success
        }
        for e in rows
    ])


@app.get("/features")
def get_features(db: Session = Depends(get_db)):
    df = load_events(db)
    return build_features(df).to_dict(orient="records")


@app.get("/anomalies")
def get_anomalies(db: Session = Depends(get_db)):
    df = load_events(db)
    features = build_features(df)
    result = calculate_anomaly_score(features)
    return result.to_dict(orient="records")


@app.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    df = load_events(db)

    alerts = []
    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_unusual_location(df))
    alerts.extend(detect_multiple_hosts(df))
    alerts.extend(detect_multiple_ips(df))

    return alerts


@app.get("/incidents")
def get_incidents(db: Session = Depends(get_db)):
    df = load_events(db)

    alerts = []
    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_unusual_location(df))
    alerts.extend(detect_multiple_hosts(df))
    alerts.extend(detect_multiple_ips(df))

    alert_df = pd.DataFrame(alerts)
    return correlate_alerts(alert_df).to_dict(orient="records")


@app.get("/analysis")
def get_analysis(db: Session = Depends(get_db)):
    df = load_events(db)

    alerts = []
    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_unusual_location(df))
    alerts.extend(detect_multiple_hosts(df))
    alerts.extend(detect_multiple_ips(df))

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))
    return [analyze_incident(row).model_dump()
            for row in incidents.to_dict(orient="records")]


@app.get("/policy")
def get_policy(db: Session = Depends(get_db)):
    df = load_events(db)

    alerts = []
    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_unusual_location(df))
    alerts.extend(detect_multiple_hosts(df))
    alerts.extend(detect_multiple_ips(df))

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))
    return [
        {
            "user_id": row["user_id"],
            **check_policy(row)
        }
        for row in incidents.to_dict(orient="records")
    ]

