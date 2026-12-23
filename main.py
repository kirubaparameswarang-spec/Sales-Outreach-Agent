
from csv_reader import read_prospects
from tool_registry import execute_tool


def main():
    prospects = read_prospects()

    acme_result = execute_tool("search_company", "Acme")

    print(f"search_company('Acme') -> {{news: {acme_result['news']}, products: {acme_result['products']}, pain_points: {acme_result['pain_points']}}}")


if __name__ == "__main__":
    main()
