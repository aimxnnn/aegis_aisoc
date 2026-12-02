# Aegis - AI SOC: Pattern-of-Life Threat Detection and Response

An autonomous security operations prototype that moves beyond static signatures
to behavioural baselines. It profiles normal user and host activity, flags
deviations in timing, volume, and destination, and uses an LLM analyst to turn
clustered alerts into readable incident reports mapped to MITRE ATT&CK.

Containment runs through bounded, reversible playbooks (revoke a session,
isolate a host) with verification and automatic rollback. A human-confirm mode
gates every action; autonomous mode acts only inside playbook bounds.

Everything runs on synthetic logs in a sandbox. No real systems are touched.

**Probable Pipeline:** log generator → baseline engine → anomaly scoring → incident
correlation → LLM analyst → policy engine → response playbooks → dashboard

**Possible Stack:** Python, FastAPI, SQLite, pandas, scikit-learn, Streamlit/React (yet to be made) 
