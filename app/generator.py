import random
from datetime import datetime, timedelta

import pandas as pd



def generate_auth_events(days=7, seed=42):
    random.seed(seed)

    users = ["user1", "user2", "user3", "user4", "user5"]
    hosts = ["host1", "host2", "host3"]
    locations = ["Bengaluru", "Mumbai", "Delhi", "Chennai"]

    events = []

    start_time = datetime.now() - timedelta(days=days)

    # Generate normal login activity
    for day in range(days):
        for user in users:
            for i in range(5):

                event_time = start_time + timedelta(
                    days=day,
                    hours=random.randint(8, 20),
                    minutes=random.randint(0, 59)
                )

                event = {
                    "timestamp": event_time,
                    "user_id": user,
                    "host_id": random.choice(hosts),
                    "source_ip": f"192.168.1.{random.randint(1, 254)}",
                    "location": random.choice(locations),
                    "success": random.choice([True, True, True, False])
                }

                events.append(event)

    # Generate suspicious brute-force login activity
    attack_time = datetime.now() - timedelta(hours=2)

    for i in range(15):
        event = {
            "timestamp": attack_time + timedelta(minutes=i),
            "user_id": "user1",
            "host_id": "host1",
            "source_ip": "203.0.113.50",
            "location": "Unknown",
            "success": False
        }

        events.append(event)

    return pd.DataFrame(events)
