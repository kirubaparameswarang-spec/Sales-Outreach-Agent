
import asyncio

# Mock prospect data
PROSPECTS = [
    {
        "contact_name": "Arun Kumar",
        "company": "TechCorp",
        "industry": "Technology"
    },
    {
        "contact_name": "Priya Sharma",
        "company": "DataFlow",
        "industry": "Data Analytics"
    },
    {
        "contact_name": "Rahul Verma",
        "company": "CloudBase",
        "industry": "Cloud Computing"
    },
    {
        "contact_name": "Divya Patel",
        "company": "InnovateTech",
        "industry": "Software"
    },
    {
        "contact_name": "Karan Singh",
        "company": "SmartSolutions",
        "industry": "IT Services"
    },
    {
        "contact_name": "Meera Nair",
        "company": "NextGen Systems",
        "industry": "Technology"
    },
    {
        "contact_name": "Vikram Rao",
        "company": "DigitalWorks",
        "industry": "Digital Marketing"
    },
    {
        "contact_name": "Ananya Das",
        "company": "FutureLabs",
        "industry": "Research and Development"
    },
    {
        "contact_name": "Sanjay Mehta",
        "company": "AlphaTech",
        "industry": "Technology"
    },
    {
        "contact_name": "Test User",
        "company": "NoResearchCorp",
        "industry": "Technology"
    }
]


# Mock company research results
SEARCH_RESULTS = {
    "TechCorp": (
        "TechCorp provides enterprise software solutions. "
        "The company focuses on business automation."
    ),
    "DataFlow": (
        "DataFlow specializes in data analytics and business intelligence."
    ),
    "CloudBase": (
        "CloudBase provides cloud infrastructure and cloud migration services."
    ),
    "InnovateTech": (
        "InnovateTech develops custom software solutions for businesses."
    ),
    "SmartSolutions": (
        "SmartSolutions provides IT consulting and technology services."
    ),
    "NextGen Systems": (
        "NextGen Systems focuses on digital transformation solutions."
    ),
    "DigitalWorks": (
        "DigitalWorks offers digital marketing and online business solutions."
    ),
    "FutureLabs": (
        "FutureLabs conducts technology research and product innovation."
    ),
    "AlphaTech": (
        "AlphaTech develops technology products for enterprise customers."
    )
}


async def mock_web_search(company: str):
    """
    Simulates a web search for company information.
    NoResearchCorp intentionally returns no result.
    """

    await asyncio.sleep(1)

    return SEARCH_RESULTS.get(company)
