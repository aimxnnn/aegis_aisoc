
from pathlib import Path
import pandas as pd

from app.database import engine, SessionLocal, Base
from app.tables import User, Host, AuthEvent

BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR.parent / "data" / "auth_events_1000_rows.xlsx"


def seed_data():
    Base.metadata.create_all(bind=engine)

    df = pd.read_excel(EXCEL_FILE)

    db = SessionLocal()

    try:
        existing_users = {user.id for user in db.query(User).all()}
        existing_hosts = {host.id for host in db.query(Host).all()}
        existing_events = {event.id for event in db.query(AuthEvent).all()}

        for user_id in df["user_id"].unique():
            user_id = int(user_id)
            if user_id not in existing_users:
                db.add(User(id=user_id, name=f"user{user_id}"))

        for host_id in df["host_id"].unique():
            host_id = int(host_id)
            if host_id not in existing_hosts:
                db.add(Host(id=host_id, name=f"host{host_id}"))

        inserted = 0

        for _, row in df.iterrows():
            event_id = int(row["id"])

            if event_id not in existing_events:
                event = AuthEvent(
                    id=event_id,
                    timestamp=str(row["timestamp"]),
                    user_id=int(row["user_id"]),
                    host_id=int(row["host_id"]),
                    source_ip=str(row["source_ip"]),
                    location=str(row["location"]),
                    success=bool(row["success"])
                )

                db.add(event)
                inserted += 1

        db.commit()

        print("Dataset seeding completed!")
        print(f"Total Excel records: {len(df)}")
        print(f"New authentication events inserted: {inserted}")
        print(f"Total authentication events in database: {db.query(AuthEvent).count()}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()

