def revoke_session(user_id):
    return {
        "action": "revoke_session",
        "user_id": user_id,
        "status": "pending"
    }


def isolate_host(host_id):
    return {
        "action": "isolate_host",
        "host_id": host_id,
        "status": "pending"
    }