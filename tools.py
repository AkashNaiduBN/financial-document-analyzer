import os
from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from crewai.tools import BaseTool


class FinancialDocumentTool(BaseTool):
    name: str = "financial_document_reader"
    description: str = "Reads and extracts cleaned text from a financial PDF document."

    def _run(self, path: str = 'data/sample.pdf') -> str:
        """Read data from a PDF file and return cleaned text."""
        try:
            docs = PyPDFLoader(path).load()
        except Exception as e:
            return f"Error reading PDF: {str(e)}"

        full_report = ""
        for data in docs:
            content = data.page_content
            content = content.replace("\n\n", "\n")  # Clean extra whitespace
            full_report += content + "\n"

        return full_report

    async def _arun(self, path: str = 'data/sample.pdf') -> str:
        # Async version (not used, but required by BaseTool)
        return self._run(path)


# Instantiate the tool so it can be reused
financial_doc_tool = FinancialDocumentTool()
