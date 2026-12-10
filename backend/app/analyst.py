
from pydantic import BaseModel


class AnalystReport(BaseModel):

    incident_title: str
    severity: str
    explanation: str
    recommendation: str
    confidence: float


def analyze_incident(incident):

    title = incident["title"]
    severity = str(incident["severity"]).strip().capitalize()
    description = incident["description"]

    explanation = (
        f"{description}. "
        "This activity may indicate an attempt "
        "to gain unauthorized access."
    )

    if severity == "High":

        recommendation = (
            "Investigate the account and review "
            "suspicious sessions."
        )

        confidence = 0.95

    elif severity == "Medium":

        recommendation = (
            "Monitor the account for unusual activity."
        )

        confidence = 0.75

    elif severity == "Low":

        recommendation = (
            "Continue monitoring the activity."
        )

        confidence = 0.60

    else:
        raise ValueError("Invalid incident severity")

    report = AnalystReport(
        incident_title=title,
        severity=severity,
        explanation=explanation,
        recommendation=recommendation,
        confidence=confidence
    )

    return report
