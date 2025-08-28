import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tools import financial_doc_tool

# Load environment variables
load_dotenv()

# Initialize the LLM using CrewAI's generic class
llm = LLM(
    model=os.getenv("OPENAI_MODEL", "openai/gpt-4o-mini"),  # configurable via .env
    temperature=0.7,
    max_tokens=512,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Financial Analyst Agent
financial_analyst = Agent(
    role="Financial Analyst",
    goal="Deliver concise, data-driven investment insights from uploaded financial documents.",
    verbose=True,
    memory=True,
    backstory=(
        "Expert at interpreting balance sheets, ratios, risks, and "
        "trends for clear investment decisions."
    ),
    tools=[financial_doc_tool],
    llm=llm,
    max_iter=2,
    max_rpm=2,
    allow_delegation=True
)

# Document Verifier Agent
verifier = Agent(
    role="Document Verifier",
    goal="Confirm if an uploaded file is a financial report before analysis begins.",
    verbose=True,
    memory=True,
    backstory="Ensures only relevant financial files are passed for further analysis.",
    tools=[financial_doc_tool],
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)

# Investment Advisor Agent
investment_advisor = Agent(
    role="Investment Advisor",
    goal="Suggest suitable investment strategies based on financial document insights.",
    verbose=True,
    backstory="Creates clear, data-backed investment recommendations tailored to client needs.",
    tools=[financial_doc_tool],
    llm=llm,
    max_iter=2,
    max_rpm=2,
    allow_delegation=False
)

# Risk Assessor Agent
risk_assessor = Agent(
    role="Risk Assessor",
    goal="Highlight risks and uncertainties found in financial reports and market context.",
    verbose=True,
    backstory="Provides detailed risk insights to guide safer investment decisions.",
    tools=[financial_doc_tool],
    llm=llm,
    max_iter=2,
    max_rpm=2,
    allow_delegation=False
)
