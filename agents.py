from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate

from tools import fetch_company_data

# Initialize model
api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(temperature=0, api_key=api_key)


# Mock analysis for demo purposes
def get_mock_analysis(company_data):
    """Generate mock analysis when API quota is exceeded"""
    company_name = company_data.get("company", "Company")
    return f"""
FINANCIAL ANALYSIS for {company_name}
=====================================

**1. Summary**
Based on recent market data, {company_name} shows positive momentum with strong operational performance and favorable market conditions.

**2. Key Insights**
- Strong revenue growth trajectory
- Market leadership in core segments
- Strategic investments in innovation
- Positive investor sentiment

**3. Risk Factors**
- Market volatility and economic uncertainties
- Competitive pressure in key markets
- Regulatory changes
- Supply chain dependencies

Overall Assessment: POSITIVE - Recommended for investment consideration"""


# Agent 1
def data_collector(company_name):
    return fetch_company_data(company_name)


# Agent 2
def analyst_agent(data):
    news = " ".join(data["news"]).lower()
    stock = data["stock"]

    # Summary
    summary = f"{data['company']} is experiencing a {stock.lower()} based on recent developments."

    # Insights
    insights = []
    if "ai" in news:
        insights.append("Strong focus on AI innovation.")
    if "expanding" in news:
        insights.append("Growth through market expansion.")
    if "loss" in news:
        insights.append("Financial performance is weak.")
    if "partnered" in news:
        insights.append("Strategic collaborations are increasing.")

    # Risks
    risks = []
    if "legal" in news:
        risks.append("Legal issues may impact growth.")
    if "loss" in news:
        risks.append("Declining financial stability.")
    if stock == "Upward trend":
        risks.append("Rapid growth could lead to volatility.")

    return f"""
SUMMARY:
{summary}

KEY INSIGHTS:
- {'\n- '.join(insights)}

RISK FACTORS:
- {'\n- '.join(risks)}
"""
