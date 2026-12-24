
from datetime import datetime, timezone

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Research(Base):
    __tablename__ = "research"

    id = Column(Integer, primary_key=True)
    run_id = Column(String(100), nullable=False)
    prospect_name = Column(String(200), nullable=False)
    company = Column(String(200), nullable=False)
    research_notes = Column(Text, nullable=True)
    status = Column(String(50))
    created_at = Column(DateTime)


class EmailDraft(Base):
    __tablename__ = "email_drafts"

    id = Column(Integer, primary_key=True, index=True)

    run_id = Column(String(100), nullable=False, index=True)
    prospect_name = Column(String(200), nullable=False)
    company = Column(String(200), nullable=False)
    industry = Column(String(200), nullable=False)

    subject = Column(String(300), nullable=False)
    subject_a = Column(String(300), nullable=True)
    subject_b = Column(String(300), nullable=True)

    body = Column(Text, nullable=False)
    personalisation_points = Column(Text, nullable=False)

    status = Column(String(50), default="DRAFT")

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )
