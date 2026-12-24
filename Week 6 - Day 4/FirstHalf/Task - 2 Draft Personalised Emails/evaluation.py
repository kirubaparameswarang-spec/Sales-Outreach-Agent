
from database import SessionLocal
from models import EmailDraft


def evaluate_email(draft):
    """Evaluate a saved email draft using simple rule-based checks."""

    body = draft.body or ""
    points = [
        point.strip()
        for point in (draft.personalisation_points or "").splitlines()
        if point.strip()
    ]

    # Relevance: personalised content and company reference.
    relevance = 5 if (
        draft.company.lower() in body.lower()
        and len(points) >= 1
    ) else 3

    # Tone: professional greeting and closing.
    professional_terms = [
        "hello", "dear", "regards", "best",
        "thank you", "appreciate"
    ]
    tone_matches = sum(
        term in body.lower()
        for term in professional_terms
    )
    tone = 5 if tone_matches >= 2 else 4 if tone_matches == 1 else 3

    # Accuracy: draft must have personalisation points.
    accuracy = 5 if (
        len(points) >= 1
        and draft.subject
        and len(body) >= 30
    ) else 3

    return {
        "company": draft.company,
        "prospect": draft.prospect_name,
        "relevance": relevance,
        "tone": tone,
        "accuracy": accuracy,
        "overall": round(
            (relevance + tone + accuracy) / 3, 2
        )
    }


def main():
    db = SessionLocal()

    try:
        drafts = (
            db.query(EmailDraft)
            .filter(
                EmailDraft.run_id == "run_2026_001",
                EmailDraft.status == "DRAFT"
            )
            .order_by(EmailDraft.id)
            .all()
        )

        if not drafts:
            print("No saved drafts found.")
            return

        results = [
            evaluate_email(draft)
            for draft in drafts
        ]

        print("\n========== EMAIL EVALUATION ==========")
        print(
            f"{'Company':<18} {'Relevance':<10} "
            f"{'Tone':<6} {'Accuracy':<10} {'Overall':<8}"
        )
        print("-" * 60)

        for result in results:
            print(
                f"{result['company']:<18} "
                f"{result['relevance']:<10} "
                f"{result['tone']:<6} "
                f"{result['accuracy']:<10} "
                f"{result['overall']:<8}"
            )

        average = sum(
            result["overall"] for result in results
        ) / len(results)

        print("-" * 60)
        print(f"Total drafts evaluated: {len(results)}")
        print(f"Average overall score: {average:.2f}/5")

        print("\n========== THREE SAMPLE DRAFTS ==========")

        for draft in drafts[:3]:
            print(f"\nCompany: {draft.company}")
            print(f"Prospect: {draft.prospect_name}")
            print(f"Subject: {draft.subject}")
            print(f"\n{draft.body}")
            print("\nPersonalisation points:")
            print(draft.personalisation_points)

    finally:
        db.close()


if __name__ == "__main__":
    main()
