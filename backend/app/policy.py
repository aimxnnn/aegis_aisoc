
def check_policy(incident):

    if "severity" not in incident:
        return {
            "approved": False,
            "decision": "Rejected",
            "reason": "Incident severity is missing"
        }

    severity = str(incident["severity"]).strip().capitalize()

    # High severity incidents
    if severity == "High":

        return {
            "approved": False,
            "decision": "Requires Human Approval",
            "reason": "High severity actions need manual approval"
        }

    # Medium severity incidents
    elif severity == "Medium":

        return {
            "approved": False,
            "decision": "Requires Human Approval",
            "reason": "Medium severity actions need review"
        }

    # Low severity incidents
    elif severity == "Low":

        return {
            "approved": True,
            "decision": "Automatically Approved",
            "reason": "Low risk activity can be monitored automatically"
        }

    # Invalid severity
    else:

        return {
            "approved": False,
            "decision": "Rejected",
            "reason": "Invalid incident severity"
        }

