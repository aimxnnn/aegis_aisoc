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
