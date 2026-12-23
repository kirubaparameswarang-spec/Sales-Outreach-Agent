
from mock_search import search_company
from linkedin_enrichment import enrich_linkedin


TOOL_REGISTRY = {}


def register_tool(name, function, risk_level):
    TOOL_REGISTRY[name] = {
        "function": function,
        "risk_level": risk_level
    }


def get_tool(name):
    return TOOL_REGISTRY.get(name)


def execute_tool(name, *args, **kwargs):
    tool = get_tool(name)

    if tool is None:
        raise ValueError(f"Tool '{name}' is not registered")

    return tool["function"](*args, **kwargs)


# Register tools
register_tool(
    name="search_company",
    function=search_company,
    risk_level="READ"
)

register_tool(
    name="enrich_linkedin",
    function=enrich_linkedin,
    risk_level="READ"
)


if __name__ == "__main__":

    print("========== TOOL REGISTRY ==========")

    for name, details in TOOL_REGISTRY.items():
        print(f"Tool: {name}")
        print(f"Risk Level: {details['risk_level']}")

    print("\n========== COMPANY SEARCH ==========")

    print(execute_tool("search_company", "Acme"))

    print("\n========== LINKEDIN ENRICHMENT ==========")

    prospect = {
        "company": "Acme",
        "contact_name": "Arun Kumar"
    }

    print(execute_tool("enrich_linkedin", prospect))
