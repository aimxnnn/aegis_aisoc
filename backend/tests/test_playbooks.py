from app.playbooks import execute_playbook


def test_playbook_requires_approval():

    incident = {
        "severity": "High"
    }

    policy = {
        "approved": False
    }

    result = execute_playbook(incident, policy)

    assert result["status"] == "pending_approval"
    assert result["actions"] == []


def test_low_severity_playbook():

    incident = {
        "severity": "Low"
    }

    policy = {
        "approved": True
    }

    result = execute_playbook(incident, policy)

    assert result["status"] == "completed"

    assert "Record security event" in result["actions"]
    assert "Continue monitoring" in result["actions"]


def test_high_severity_playbook():

    incident = {
        "severity": "High"
    }

    policy = {
        "approved": True
    }

    result = execute_playbook(incident, policy)

    assert result["status"] == "completed"

    assert "Flag suspicious account" in result["actions"]
    assert "Notify security analyst" in result["actions"]
