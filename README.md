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
- Alert correlation and incident creation
- AI-assisted incident analysis
- Policy-based response approval
- Simulated response playbooks
- React dashboard

### Technology Stack
- Python, FastAPI, SQLite, SQLAlchemy
- Pandas, NumPy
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

### API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Backend status |
| GET | /events | All authentication events |
| GET | /features | Behavioural features per user |
| GET | /anomalies | Anomaly scores per user |
| GET | /alerts | Detected security alerts |
| GET | /incidents | Alerts grouped into incidents |
| GET | /analysis | Analyst report for each incident |
| GET | /policy | Policy decision for each incident |
| POST | /response | Run the simulated response playbooks |
