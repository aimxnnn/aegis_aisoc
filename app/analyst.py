
from pydantic import BaseModel


# Define the structure of an analyst report
class AnalystReport(BaseModel):

    incident_title: str
    severity: str
    explanation: str
    recommendation: str
    confidence: float


# Generate an incident analysis
def analyze_incident(incident):

    title = incident["title"]
    severity = incident["severity"]
    description = incident["description"]

    # Generate explanation based on incident details
    explanation = (
        f"{description}. "
        "This activity may indicate an attempt "
        "to gain unauthorized access."
    )

    # Recommend an action based on severity
    if severity == "High":
        recommendation = "Investigate the account and revoke suspicious sessions."
        confidence = 0.95

    elif severity == "Medium":
        recommendation = "Monitor the account for unusual activity."
        confidence = 0.75

    else:
        recommendation = "Continue monitoring the activity."
        confidence = 0.60

    # Create structured report
    report = AnalystReport(
        incident_title=title,
        severity=severity,
        explanation=explanation,
        recommendation=recommendation,
        confidence=confidence
    )

    return report
