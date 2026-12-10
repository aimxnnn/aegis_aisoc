from pathlib import Path
import pandas as pd

from app.database import engine, SessionLocal, Base
from app.tables import User, Host, AuthEvent


BASE_DIR = Path(__file__).resolve().parent.parent
EXCEL_FILE = BASE_DIR.parent / "data" / "auth_events_1000_rows.xlsx"


def seed_data():

    Base.metadata.create_all(bind=engine)

    if not EXCEL_FILE.exists():
        raise FileNotFoundError("Excel dataset not found: " + str(EXCEL_FILE))

    df = pd.read_excel(EXCEL_FILE)

    required_columns = [
        "id", "timestamp", "user_id", "host_id",
        "source_ip", "location", "success"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(column + " column is missing")

    if df["id"].duplicated().any():
        raise ValueError("Duplicate event IDs found in Excel file")

    db = SessionLocal()

    try:

        existing_users = {
            user.id for user in db.query(User).all()
        }

        existing_hosts = {
            host.id for host in db.query(Host).all()
        }

        existing_events = {
            event.id for event in db.query(AuthEvent).all()
        }

        for user_id in df["user_id"].unique():

            user_id = int(user_id)

            if user_id not in existing_users:
                db.add(User(
                    id=user_id,
                    name=f"user{user_id}"
                ))

        for host_id in df["host_id"].unique():

            host_id = int(host_id)

            if host_id not in existing_hosts:
                db.add(Host(
                    id=host_id,
                    name=f"host{host_id}"
                ))

        db.flush()

        inserted = 0

        for _, row in df.iterrows():

            event_id = int(row["id"])

            if event_id in existing_events:
                continue

            success_value = str(row["success"]).strip().lower()

            if success_value in ["true", "1"]:
                success = True
            elif success_value in ["false", "0"]:
                success = False
            else:
                raise ValueError("Invalid success value in Excel dataset")

            event = AuthEvent(
                id=event_id,
                timestamp=str(row["timestamp"]),
                user_id=int(row["user_id"]),
                host_id=int(row["host_id"]),
                source_ip=str(row["source_ip"]),
                location=str(row["location"]),
                success=success
            )

            db.add(event)
            existing_events.add(event_id)
            inserted += 1

        db.commit()

        print("Dataset seeding completed!")
        print("Total Excel records:", len(df))
        print("New events inserted:", inserted)
        print("Total database events:", db.query(AuthEvent).count())

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_data()
