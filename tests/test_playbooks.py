
def execute_playbook(incident, policy):
    """
    Simulate a security response playbook.
    No real systems or accounts are modified.
    """

    if not policy["approved"]:
        return {
            "status": "pending_approval",
            "message": "Action requires human approval",
            "actions": []
        }

    severity = incident["severity"]

    if severity == "Low":
        actions = [
            "Record security event",
            "Continue monitoring"
        ]
    else:
        actions = [
            "Record security event",
            "Flag suspicious account",
            "Notify security analyst"
        ]

    return {
        "status": "completed",
        "message": "Playbook simulation completed",
        "actions": actions
    }