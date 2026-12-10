
from app.analyst import analyze_incident, AnalystReport


def test_analyze_incident():

    incident = {
        "title": "Suspicious Login Activity",
        "severity": "High",
        "description": "Six failed login attempts detected"
    }

    report = analyze_incident(incident)

    assert isinstance(report, AnalystReport)

    assert report.incident_title == "Suspicious Login Activity"
    assert report.severity == "High"

    assert "Investigate" in report.recommendation

    assert 0 <= report.confidence <= 1
