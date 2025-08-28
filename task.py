from crewai import Task
from agents import financial_analyst

# Task: Analyze Financial Document
analyze_financial_document = Task(
    description="Analyze the uploaded financial document and answer the user query: {query}. Provide clear insights, ratios, risks, and recommendations.",
    expected_output="""A structured report containing:
    - Document summary
    - Key financial ratios or highlights
    - Market risks and opportunities
    - Actionable investment recommendations""",
    agent=financial_analyst,
    async_execution=False,
)
