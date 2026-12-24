
import asyncio
import os

from dotenv import load_dotenv

from database import create_tables, SessionLocal
from research_agent import run_research
from mock_search import PROSPECTS

load_dotenv()

RUN_ID = os.getenv("RUN_ID", "run_2026_001")


async def main():

    print("=" * 50)
    print("       SALES OUTREACH AGENT")
    print("          RESEARCH STEP")
    print("=" * 50)

    print(f"\nRun ID: {RUN_ID}")

    print("\n========== PROSPECT RESEARCH ==========\n")

    create_tables()

    db = SessionLocal()

    try:
        successful, failed = await run_research(
            RUN_ID,
            db
        )

        print("\n" + "=" * 50)
        print("             RESEARCH SUMMARY")
        print("=" * 50)

        print(f"\nTotal prospects: {len(PROSPECTS)}")
        print(f"Successfully researched: {successful}")
        print(f"No research or failures: {failed}")

        print(
            f"\nResearched {successful}/{len(PROSPECTS)} "
            f"prospects ({failed} no result)"
        )

        print(f"\nRun id: {RUN_ID}")

        print("\nResearch notes saved to database.")
        print("Audit trail updated successfully.")

        print("\nConcepts: agent workflow, concurrency limit,")
        print("          handling missing data")

        print("=" * 50)

    finally:
        db.close()


if __name__ == "__main__":
    asyncio.run(main())
