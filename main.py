
from csv_reader import read_prospects
from tool_registry import execute_tool


def main():

    print("==========================================")
    print("       SALES OUTREACH AGENT")
    print("==========================================")

    # Step 1: Read and validate prospects
    print("\n========== PROSPECT CSV ==========")

    prospects = read_prospects()

    # Step 2: Company search and LinkedIn enrichment
    print("\n========== PROSPECT ENRICHMENT ==========")

    for prospect in prospects:

        company = prospect["company"]

        print(f"\nCompany: {company}")
        print(f"Contact: {prospect['contact_name']}")

        # Mock company search
        search_result = execute_tool(
            "search_company",
            company
        )

        print("Company Search:")
        print(search_result)

        # Mock LinkedIn enrichment
        linkedin_result = execute_tool(
            "enrich_linkedin",
            prospect
        )

        print("LinkedIn Summary:")
        print(linkedin_result["linkedin_summary"])

    print("\n==========================================")
    print("SALES OUTREACH AGENT COMPLETED")
    print("==========================================")


if __name__ == "__main__":
    main()
