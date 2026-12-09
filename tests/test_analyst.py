
from app.analyst import analyze_incident, AnalystReport


def test_analyze_incident():

    incident = {
        "title": "Suspicious Login Activity",
        "severity": "High",
        "description": "Six failed login attempts detected"
    }

    report = analyze_incident(incident)

    # Check report type
    assert isinstance(report, AnalystReport)

    # Check report information
    assert report.incident_title == "Suspicious Login Activity"
    assert report.severity == "High"

    # Check recommendation
    assert "Investigate" in report.recommendation

    # Check confidence
    assert 0 <= report.confidence <= 1
