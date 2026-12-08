from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey
from sqlalchemy import create_engine, Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base, sessionmaker

# Connect to our SQLite database
DATABASE_URL = "sqlite:///./soc.db"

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


# 1. Users table
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    usual_hours = Column(String)
    usual_location = Column(String)


# 2. Hosts table
class Host(Base):
    __tablename__ = "hosts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    status = Column(String, default="active")


# 3. Sessions table
class Session(Base):
    __tablename__ = "sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    host_id = Column(Integer, ForeignKey("hosts.id"))
    status = Column(String, default="active")


# 4. Authentication Events table
class AuthEvent(Base):
    __tablename__ = "auth_events"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    host_id = Column(Integer, ForeignKey("hosts.id"))
    source_ip = Column(String)
    location = Column(String)
    success = Column(Boolean)


# 5. Network Events table
class NetEvent(Base):
    __tablename__ = "net_events"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    src_host = Column(String)
    dst_host = Column(String)
    dst_port = Column(Integer)
    bytes_out = Column(Integer)
    bytes_in = Column(Integer)


# 6. Alerts table
class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    event_id = Column(Integer)
    alert_type = Column(String)
    severity = Column(String)
    description = Column(String)
    timestamp = Column(String)


# 7. Incidents table
class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    description = Column(String)
    severity = Column(String)
    status = Column(String, default="open")
    created_at = Column(String)


# 8. Actions table
class Action(Base):
    __tablename__ = "actions"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(Integer, ForeignKey("incidents.id"))
    action_type = Column(String)
    target = Column(String)
    status = Column(String, default="pending")
    timestamp = Column(String)


# 9. Audit Log table
class AuditLog(Base):
    __tablename__ = "audit_log"

    id = Column(Integer, primary_key=True, index=True)
    action = Column(String)
    details = Column(String)
    timestamp = Column(String)
