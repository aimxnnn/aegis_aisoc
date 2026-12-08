
def check_policy(incident):

    severity = incident["severity"]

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
    else:
        return {
            "approved": True,
            "decision": "Automatically Approved",
            "reason": "Low risk activity can be monitored automatically"
        }
