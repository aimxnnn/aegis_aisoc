
from app.policy import check_policy


def test_high_severity_policy():

    incident = {
        "severity": "High"
    }

    result = check_policy(incident)

    assert result["approved"] == False
    assert result["decision"] == "Requires Human Approval"


def test_low_severity_policy():

    incident = {
        "severity": "Low"
    }

    result = check_policy(incident)

    assert result["approved"] == True
    assert result["decision"] == "Automatically Approved"
