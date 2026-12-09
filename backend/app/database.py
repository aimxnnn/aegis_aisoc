
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Get the project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Database file location
DATABASE_URL = f"sqlite:///{(BASE_DIR / 'soc.db').as_posix()}"

# Connect to SQLite
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Create the base class for database tables
Base = declarative_base()

# Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Provide database sessions to API endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
