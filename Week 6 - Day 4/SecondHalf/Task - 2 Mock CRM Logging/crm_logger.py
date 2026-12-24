
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from sqlalchemy import Column, DateTime, Integer, String, Text, UniqueConstraint
from sqlalchemy.orm import declarative_base

# Connect to the existing FirstHalf database.
PROJECT_DIR = Path(__file__).resolve().parents[2]
FIRST_HALF_DIR = (
    PROJECT_DIR / "FirstHalf" / "Task - 2 Draft Personalised Emails"
)

os.chdir(FIRST_HALF_DIR)
sys.path.insert(0, str(FIRST_HALF_DIR))

from database import engine, SessionLocal
from models import EmailDraft

# CRM table shares the existing database.
CRMBase = declarative_base()


class CRMActivity(CRMBase):
    __tablename__ = "crm_activities"

    id = Column(Integer, primary_key=True, index=True)
    prospect_id = Column(Integer, nullable=False)
    draft_id = Column(Integer, nullable=False)
    email_subject = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    sent_at = Column(DateTime(timezone=True), nullable=False)
    run_id = Column(String, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "prospect_id",
            "run_id",
            name="uq_crm_prospect_run"
        ),
    )


def initialize_crm():
    CRMBase.metadata.create_all(bind=engine)


def process_approved_emails(run_id):
    initialize_crm()

    db = SessionLocal()
    sent_count = 0
    skipped_count = 0

    try:
        drafts = (
            db.query(EmailDraft)
           .filter(
    EmailDraft.run_id == run_id,
    EmailDraft.status.in_(["APPROVED", "SENT"])
)
            .order_by(EmailDraft.id)
            .all()
        )

        print("\n========== MOCK CRM EMAIL SENDING ==========")

        for draft in drafts:
            existing = (
                db.query(CRMActivity)
                .filter(
                    CRMActivity.prospect_id == draft.id,
                    CRMActivity.run_id == run_id
                )
                .first()
            )

            if existing:
                print(f"SKIPPED: {draft.company} - already logged")
                skipped_count += 1
                continue

            # Mock send only: no real email is sent.
            print("\nMOCK EMAIL SENT")
            print("To:", draft.prospect_name)
            print("Company:", draft.company)
            print("Subject:", draft.subject)
            print("Body:")
            print(draft.body)

            activity = CRMActivity(
                prospect_id=draft.id,
                draft_id=draft.id,
                email_subject=draft.subject,
                body=draft.body,
                sent_at=datetime.now(timezone.utc),
                run_id=run_id
            )

            db.add(activity)
            draft.status = "SENT"
            sent_count += 1

        db.commit()

        print("\n========== CRM SUMMARY ==========")
        print("Run ID:", run_id)
        print("New emails sent and logged:", sent_count)
        print("Already logged:", skipped_count)

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def show_crm_history(run_id):
    initialize_crm()

    db = SessionLocal()

    try:
        activities = (
            db.query(CRMActivity)
            .filter(CRMActivity.run_id == run_id)
            .order_by(CRMActivity.id)
            .all()
        )

        print("\n========== CRM ACTIVITY HISTORY ==========")
        print("Run ID:", run_id)
        print("Total CRM activities:", len(activities))

        for activity in activities:
            print(
                f"\nCRM ID: {activity.id}"
                f"\nProspect ID: {activity.prospect_id}"
                f"\nDraft ID: {activity.draft_id}"
                f"\nSubject: {activity.email_subject}"
                f"\nSent At: {activity.sent_at}"
            )

    finally:
        db.close()


if __name__ == "__main__":
    RUN_ID = "run_2026_001"

    process_approved_emails(RUN_ID)
    show_crm_history(RUN_ID)
