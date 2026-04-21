from agents import data_collector, analyst_agent

def run_system(company_name):
    print("Running Multi-Agent System...\n")

    data = data_collector(company_name)
    print("Data Collected:\n", data, "\n")

    analysis = analyst_agent(data)

    return analysis

if __name__ == "__main__":
    company = input("Enter company name: ")
    result = run_system(company)

    print("\nFinal Analysis:\n")
    print(result)