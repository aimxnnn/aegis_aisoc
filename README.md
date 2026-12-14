# AEGIS AI-SOC
## Pattern-of-Life Threat Detection and Response

### Project Overview
AEGIS is an AI-powered Security Operations Center (SOC) prototype that detects suspicious authentication activity using behavioural analysis.

It analyses user and host activity, identifies unusual patterns, generates security alerts, correlates alerts into incidents, and provides recommendations for security analysts.

Everything runs on synthetic logs. Response actions are simulated and no real systems or accounts are touched.

### Key Features
- Authentication event generation
- Behavioural feature extraction
- Brute-force attack detection
- Unusual location and device detection
- Anomaly scoring
- Machine learning detection (Isolation Forest on 10-minute activity windows)
- Alert correlation and incident creation
- AI-assisted incident analysis
- Policy-based response approval
- Simulated response playbooks
- React dashboard

### Technology Stack
- Python, FastAPI, SQLite, SQLAlchemy
- Pandas, NumPy, scikit-learn
- Pytest
- React, Vite

### Project Structure
```text
aegis_aisoc/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── tables.py
│   │   ├── seed.py
│   │   ├── generator.py
│   │   ├── features.py
│   │   ├── rules.py
│   │   ├── ml.py
│   │   ├── scorer.py
│   │   ├── correlator.py
│   │   ├── analyst.py
│   │   ├── policy.py
│   │   └── playbooks.py
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── data/
│   └── auth_events_1000_rows.xlsx
├── docs/
├── .gitignore
└── README.md
```

### How to Run

Backend (from the `backend` folder):
```bash
pip install -r requirements.txt
python -m app.seed
uvicorn app.main:app --reload
```
If you change the database tables, delete `backend/soc.db` and run `python -m app.seed` again.

Frontend (from the `frontend` folder, in a second terminal):
```bash
npm install
npm run dev
```
Open http://localhost:5173. The frontend sends `/api` requests to the backend on port 8000.

Tests (from the `backend` folder):
```bash
python -m pytest
```

### Machine Learning
Besides the rules, AEGIS uses an Isolation Forest from scikit-learn.

1. Events are grouped into 10-minute windows per user (logins, failed logins, hour of day).
2. The model is trained on the first 4 days, which are treated as normal activity.
3. Windows from day 5 onwards are scored. A score of 0.77 or higher creates an "Anomalous Activity" alert.

The model is saved as `backend/model.joblib`. It trains automatically the first time it is needed, and again by itself whenever the first 4 days of data change. New events after day 4 do not trigger a retrain. You can also call `POST /train` to force one. The 0.77 threshold was tuned on the included dataset (`ALERT_SCORE` in `ml.py`), so it needs retuning if you use different data.

### API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Backend status |
| GET | /events | All authentication events |
| GET | /features | Behavioural
