
import os
from dotenv import load_dotenv
from sqlalchemy.orm import Session

from database import engine, SessionLocal
from models import Base, Research, EmailDraft
from email_agent import generate_email
from guardrails import check_grounding

load_dotenv()

RUN_ID = os.getenv("RUN_ID", "run_2026_001")

INDUSTRIES = {
    "TechCorp": "Technology",
    "DataFlow": "Data Analytics",
    "CloudBase": "Cloud Computing",
    "InnovateTech": "Software",
    "SmartSolutions": "IT Services",
    "NextGen Systems": "Technology",
    "DigitalWorks": "Digital Marketing",
    "FutureLabs": "Research and Development",
    "AlphaTech": "Technology",
    "NoResearchCorp": "Technology"
}


def main():
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()

    try:
        prospects = (
            db.query(Research)
            .filter(Research.run_id == RUN_ID)
            .order_by(Research.id)
            .all()
        )

        print("\n========== EMAIL GENERATION ==========")

        drafts_created = 0
        skipped = 0

        for index, prospect in enumerate(prospects, start=1):

            # Skip prospects without completed research.
            if (
                not prospect.research_notes
                or (prospect.status or "").strip().lower()
                != "completed"
            ):
                print(
                    f"[{index}/10] Skipping {prospect.company}: "
                    "No research available"
                )
                skipped += 1
                continue

            # Prevent duplicate drafts.
            existing = (
                db.query(EmailDraft)
                .filter(
                    EmailDraft.run_id == RUN_ID,
                    EmailDraft.company == prospect.company
                )
                .first()
            )

            if existing:
                print(
                    f"[{index}/10] Already drafted: "
                    f"{prospect.company}"
                )
                skipped += 1
                continue

            try:
                industry = INDUSTRIES.get(
                    prospect.company,
                    "Technology"
                )

                # Generate personalised email.
                email = generate_email(
                    contact_name=prospect.prospect_name,
                    company=prospect.company,
                    industry=industry,
                    research_notes=prospect.research_notes
                )

                # Validate personalisation grounding.
                grounded, reason = check_grounding(
                    email,
                    prospect.research_notes,
                    prospect.prospect_name,
                    prospect.company
                )

                if not grounded:
                    print(
                        f"[{index}/10] Rejected "
                        f"{prospect.company}: {reason}"
                    )
                    skipped += 1
                    continue

                # Save validated email as a draft.
                draft = EmailDraft(
                    run_id=RUN_ID,
                    prospect_name=prospect.prospect_name,
                    company=prospect.company,
                    industry=industry,
                    subject=email.subject,
                    subject_a=email.subject_a,
                    subject_b=email.subject_b,
                    body=email.body,
                    personalisation_points="\n".join(
                        email.personalisation_points
                    ),
                    status="DRAFT"
                )

                db.add(draft)
                db.commit()

                drafts_created += 1

                print(
                    f"[{index}/10] Draft created for "
                    f"{prospect.company}"
                )

            except Exception as error:
                db.rollback()
                skipped += 1

                print(
                    f"[{index}/10] Error for "
                    f"{prospect.company}: {error}"
                )

        # Final database count.
        total_drafts = (
            db.query(EmailDraft)
            .filter(EmailDraft.run_id == RUN_ID)
            .count()
        )

        print("\n========== SUMMARY ==========")
        print(f"New drafts created: {drafts_created}")
        print(f"Skipped: {skipped}")
        print(f"Total saved drafts: {total_drafts}")
        print("Draft status: DRAFT")

    finally:
        db.close()


if __name__ == "__main__":
    main()
