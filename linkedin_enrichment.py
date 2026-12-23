
import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "linkedin_data.json"


def enrich_linkedin(prospect):
    """
    Mock LinkedIn enrichment tool.
    Returns a professional summary for a prospect's company.
    """

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        linkedin_data = json.load(file)

    company = prospect["company"]

    summary = linkedin_data.get(company)

    if summary is None:
        return {
            "company": company,
            "linkedin_summary": "No mock LinkedIn profile available."
        }

    return {
        "company": company,
        "contact_name": prospect["contact_name"],
        "linkedin_summary": summary
    }


if __name__ == "__main__":

    sample_prospect = {
        "company": "Acme",
        "contact_name": "Arun Kumar"
    }

    result = enrich_linkedin(sample_prospect)

    print("========== LINKEDIN ENRICHMENT ==========")
    print(result)
