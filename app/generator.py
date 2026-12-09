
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

    # Generate suspicious login activity
    attack_time = datetime.now() - timedelta(minutes=10)

    for i in range(6):
        event = {
            "timestamp": attack_time + timedelta(seconds=i * 8),
            "user_id": "user1",
            "host_id": "host3",
            "source_ip": "185.100.20.10",
            "location": "Mumbai",
            "success": False
        }

        events.append(event)

    # Successful login after failed attempts
    events.append({
        "timestamp": attack_time + timedelta(seconds=50),
        "user_id": "user1",
        "host_id": "host3",
        "source_ip": "185.100.20.10",
        "location": "Mumbai",
        "success": True
    })

    return pd.DataFrame(events)
