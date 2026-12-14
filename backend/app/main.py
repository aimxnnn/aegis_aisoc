from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import pandas as pd

from app.database import Base, engine, get_db
from app.tables import AuthEvent

from app.features import build_features
from app.kmeans_model import detect_kmeans_anomalies 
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
from app.playbooks import execute_playbook


app = FastAPI(title="AI SOC Backend")

Base.metadata.create_all(bind=engine)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "AI SOC Backend is running"
    }


# Health endpoint
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# Load authentication events
def load_events(db):

    rows = db.query(AuthEvent).all()

    columns = [
        "id",
        "timestamp",
        "user_id",
        "host_id",
        "source_ip",
        "location",
        "success"
    ]

    data = []

    for row in rows:

        data.append({
            "id": row.id,
            "timestamp": row.timestamp,
            "user_id": row.user_id,
            "host_id": row.host_id,
            "source_ip": row.source_ip,
            "location": row.location,
            "success": row.success
        })

    return pd.DataFrame(data, columns=columns)


# Generate alerts
def generate_alerts(df): 


@app.get("/anomalies")
def get_anomalies(db: Session = Depends(get_db)):
    df = load_events(db)
    features = build_features(df)
    result = calculate_anomaly_score(features)
    return result.to_dict(orient="records")

@app.get("/kmeans")
def get_kmeans_anomalies(db: Session = Depends(get_db)):
    df = load_events(db)
    features = build_features(df)
    result = detect_kmeans_anomalies(features)
    return result.to_dict(orient="records") 

# K-Means anomaly detection endpoint
@app.get("/kmeans")
def get_kmeans_anomalies(db: Session = Depends(get_db)):

    df = load_events(db)

    if df.empty:
        return []

    features = build_features(df)

    result = detect_kmeans_anomalies(features)

    return result.to_dict(orient="records") 


@app.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):
    df = load_events(db)
>>>>>>> 524e15a (Add K-Means anomaly detection model)

    alerts = []

    if df.empty:
        return alerts

    alerts.extend(detect_brute_force(df))
    alerts.extend(detect_unusual_location(df))
    alerts.extend(detect_multiple_hosts(df))
    alerts.extend(detect_multiple_ips(df))

    return alerts


# Events endpoint
@app.get("/events")
def get_events(db: Session = Depends(get_db)):

    df = load_events(db)

    return df.to_dict(orient="records")


# Features endpoint
@app.get("/features")
def get_features(db: Session = Depends(get_db)):

    df = load_events(db)

    if df.empty:
        return []

    features = build_features(df)

    return features.to_dict(orient="records")


# Anomaly endpoint
@app.get("/anomalies")
def get_anomalies(db: Session = Depends(get_db)):

    df = load_events(db)

    if df.empty:
        return []

    features = build_features(df)

    anomalies = calculate_anomaly_score(features)

    return anomalies.to_dict(orient="records")


# Alerts endpoint
@app.get("/alerts")
def get_alerts(db: Session = Depends(get_db)):

    df = load_events(db)

    alerts = generate_alerts(df)

    return alerts


# Incidents endpoint
@app.get("/incidents")
def get_incidents(db: Session = Depends(get_db)):

    df = load_events(db)

    alerts = generate_alerts(df)

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))

    return incidents.to_dict(orient="records")


# Analyst endpoint
@app.get("/analysis")
def get_analysis(db: Session = Depends(get_db)):

    df = load_events(db)

    alerts = generate_alerts(df)

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))

    reports = []

    for _, row in incidents.iterrows():

        report = analyze_incident(row.to_dict()).model_dump()

        report["user_id"] = int(row["user_id"])

        reports.append(report)

    return reports


# Policy endpoint
@app.get("/policy")
def get_policy(db: Session = Depends(get_db)):

    df = load_events(db)

    alerts = generate_alerts(df)

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))

    results = []

    for _, row in incidents.iterrows():

        incident = row.to_dict()

        decision = check_policy(incident)

        results.append({
            "user_id": incident["user_id"],
            "severity": incident["severity"],
            **decision
        })

    return results


# Simulated response endpoint
@app.post("/response")
def run_response(db: Session = Depends(get_db)):

    df = load_events(db)

    alerts = generate_alerts(df)

    if not alerts:
        return []

    incidents = correlate_alerts(pd.DataFrame(alerts))

    results = []

    for _, row in incidents.iterrows():

        incident = row.to_dict()

        decision = check_policy(incident)

        results.append({
            "user_id": incident["user_id"],
            "decision": decision,
            "action": execute_playbook(incident, decision)
        })

    return results
