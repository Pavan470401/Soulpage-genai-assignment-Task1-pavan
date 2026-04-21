import random

def fetch_company_data(company_name: str):
    scenarios = [
        {
            "news": [
                f"{company_name} launched a new AI product.",
                f"{company_name} is expanding globally."
            ],
            "stock": "Upward trend"
        },
        {
            "news": [
                f"{company_name} faced legal challenges.",
                f"{company_name} reported quarterly losses."
            ],
            "stock": "Downward trend"
        },
        {
            "news": [
                f"{company_name} partnered with another tech firm.",
                f"{company_name} is investing in research."
            ],
            "stock": "Stable"
        }
    ]

    data = random.choice(scenarios)
    data["company"] = company_name

    return data