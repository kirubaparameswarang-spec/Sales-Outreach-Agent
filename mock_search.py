
import json
from pathlib import Path


DATA_FILE = Path(__file__).parent / "company_data.json"


def search_company(name):
    """
    Mock web search tool.
    Returns company news, products and pain points from JSON.
    """

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        company_data = json.load(file)

    company = company_data.get(name)

    if company is None:
        return {
            "error": f"No mock search data found for {name}"
        }

    return {
        "news": company["news"],
        "products": company["products"],
        "pain_points": company["pain_points"]
    }


if __name__ == "__main__":
    result = search_company("Acme")

    print("search_company('Acme') ->")
    print(result)
