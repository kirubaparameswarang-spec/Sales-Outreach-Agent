
import asyncio

from sqlalchemy.orm import Session

from mock_search import PROSPECTS, mock_web_search
from models import Research
from audit import log_action


async def research_prospect(
    prospect: dict,
    run_id: str,
    semaphore: asyncio.Semaphore,
    db: Session
):
    company = prospect["company"]
    contact_name = prospect["contact_name"]

    async with semaphore:

        print(f"Researching {company}...")

        log_action(
            db,
            run_id,
            "SEARCH_STARTED",
            company,
            "Mock web search started"
        )

        try:
            research_notes = await mock_web_search(company)

            if not research_notes:
                print(f"No search results found for {company}")

                research_record = Research(
                    run_id=run_id,
                    prospect_name=contact_name,
                    company=company,
                    research_notes=None,
                    status="no research"
                )

                db.add(research_record)
                db.commit()

                log_action(
                    db,
                    run_id,
                    "NO_RESEARCH",
                    company,
                    "No search result available"
                )

                return False

            print(f"Research completed for {company}")

            research_record = Research(
                run_id=run_id,
                prospect_name=contact_name,
                company=company,
                research_notes=research_notes,
                status="completed"
            )

            db.add(research_record)
            db.commit()

            log_action(
                db,
                run_id,
                "SEARCH_COMPLETED",
                company,
                research_notes
            )

            log_action(
                db,
                run_id,
                "RESEARCH_SAVED",
                company,
                "Research notes saved to database"
            )

            return True

        except Exception as error:
            db.rollback()

            log_action(
                db,
                run_id,
                "SEARCH_FAILED",
                company,
                str(error)
            )

            print(f"Research failed for {company}: {error}")

            return False


async def run_research(run_id: str, db: Session):

    semaphore = asyncio.Semaphore(3)

    log_action(
        db,
        run_id,
        "RUN_STARTED",
        details="Research workflow started"
    )

    tasks = [
        research_prospect(
            prospect,
            run_id,
            semaphore,
            db
        )
        for prospect in PROSPECTS
    ]

    results = await asyncio.gather(*tasks)

    successful = sum(results)
    failed = len(PROSPECTS) - successful

    log_action(
        db,
        run_id,
        "RUN_COMPLETED",
        details=(
            f"Research completed: {successful}/{len(PROSPECTS)}. "
            f"No research or failures: {failed}"
        )
    )

    return successful, failed
