
from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, Text, DateTime
from database import Base


class Research(Base):
    __tablename__ = "research"

    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(String(100), index=True, nullable=False)
    prospect_name = Column(String(200), nullable=False)
    company = Column(String(200), nullable=False)
    research_notes = Column(Text, nullable=True)
    status = Column(String(50), default="completed")
    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    run_id = Column(String(100), index=True, nullable=False)
    prospect_name = Column(String(200), nullable=True)
    action = Column(String(200), nullable=False)
    details = Column(Text, nullable=True)
    timestamp = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )
