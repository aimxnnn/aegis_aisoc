def revoke_session(user_id):
    if user_id is None or str(user_id).strip() == "":
        raise ValueError("User ID is required")

    return {
        "action": "revoke_session",
        "user_id": user_id,
        "status": "pending",
        "message": "Session revocation is simulated and awaiting execution"
    }


def isolate_host(host_id):
    if host_id is None or str(host_id).strip() == "":
        raise ValueError("Host ID is required")

    return {
        "action": "isolate_host",
        "host_id": host_id,
        "status": "pending",
        "message": "Host isolation is simulated and awaiting execution"
    }


def execute_playbook(incident, policy):
    """
    Simulate security response actions.
    No real systems or accounts are modified.
    """

    if not policy["approved"]:
        return {
            "status": "pending_approval",
            "message": "Action requires human approval",
            "actions": []
        }

    severity = str(incident["severity"]).strip().capitalize()

    if severity == "Low":
        actions = [
            "Record security event",
            "Continue monitoring"
        ]

    elif severity in ["High", "Medium"]:
        actions = [
            "Record security event",
            "Flag suspicious account",
            "Notify security analyst"
        ]

    else:
        return {
            "status": "rejected",
            "message": "Invalid incident severity",
            "actions": []
        }

    return {
        "status": "completed",
        "message": "Playbook simulation completed",
        "actions": actions
    }

