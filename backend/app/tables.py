
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.database import Base


# 1. Users table
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    usual_hours = Column(String)
    usual_location = Column(String)
    usual_host_id = Column(Integer, ForeignKey("hosts.id"), nullable=True)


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
    event_id = Column(Integer, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    host_id = Column(Integer, ForeignKey("hosts.id"), nullable=True)
    source_ip = Column(String, nullable=True)
    location = Column(String, nullable=True)
    failed_attempts = Column(Integer, nullable=True)
    alert_type = Column(String)
    severity = Column(String)
    description = Column(String)
    timestamp = Column(String)


# 7. Incidents table
class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String)
    description = Column(String)
    severity = Column(String)
    status = Column(String, default="open")
    alert_count = Column(Integer, default=0)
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
