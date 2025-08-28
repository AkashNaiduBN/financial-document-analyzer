# Financial Document Analyzer

A **FastAPI + CrewAI** application that analyzes financial documents and provides **investment insights**, **risk assessment**, and **structured recommendations**.

This project was developed as part of the **AI Internship Debugging Assignment**. The system takes a PDF financial document and a user query, processes it via CrewAI agents, and returns detailed financial analysis.


## Features
- Upload and analyze financial PDFs.
- Agents:
  - **Financial Analyst** – Extracts insights and ratios.
  - **Document Verifier** – Checks document relevance.
  - **Investment Advisor** – Suggests data-driven investment strategies.
  - **Risk Assessor** – Highlights potential risks.
- Sequential agent processing using CrewAI.
- FastAPI interactive Swagger UI at `/docs`.

---

## Bugs Found and Fixes

1. **Agent tool validation error**
   - **Issue:** CrewAI Agent required `BaseTool` or a wrapped tool instance, but the code was passing a raw function reference, causing `ValidationError`.
   - **Fix:** Wrapped all tool functions correctly and passed them in the `tools` parameter for all agents.

2. **Model access error**
   - **Issue:** The code was using `gpt-4` in the LLM, but the OpenAI key did not have access, causing `OpenAIException`.
   - **Fix:** Updated `.env` to use `OPENAI_MODEL=openai/gpt-4o-mini`, and updated `agents.py` to read the model dynamically from `.env`.

3. **Form data multipart missing**
   - **Issue:** FastAPI `/analyze` endpoint required file upload support, but `python-multipart` was not installed, causing `RuntimeError`.
   - **Fix:** Installed `python-multipart` and added it to `requirements.txt`.

4. **Rate limit handling**
   - **Issue:** OpenAI API quota exceeded during testing, leading to `RateLimitError`.
   - **Fix:** Logged the error; advised that testing requires a valid API key with quota. Also added exception handling in the API.

5. **Directory and file handling**
   - **Issue:** Uploaded files were saved to a `data/` directory which might not exist, causing errors.
   - **Fix:** Added `os.makedirs("data", exist_ok=True)` to ensure the directory exists before saving files.

6. **Clean-up of uploaded files**
   - **Issue:** Temporary files were not deleted after processing, potentially causing clutter.
   - **Fix:** Added a `finally` block to remove files after processing.

7. **Async/Await consistency**
   - **Issue:** Reading uploaded file content was not properly awaited, potentially causing issues.
   - **Fix:** Used `await file.read()` to ensure asynchronous handling.

8. **Incorrect tool imports**
   - **Issue:** Tools were incorrectly imported or misnamed, e.g., `FinancialDocumentTool.read_data_tool`.
   - **Fix:** Standardized tool imports as `financial_doc_tool` and updated all agent definitions.

9. **Endpoint consistency**
   - **Issue:** `analyze_financial_document` function name conflicted with `Task` object name in `task.py`.
   - **Fix:** Renamed endpoint function to avoid shadowing.

10. **LLM initialization**
    - **Issue:** API key was hardcoded or not loaded properly.
    - **Fix:** Loaded API key securely from `.env` using `os.getenv("OPENAI_API_KEY")`.

11. **Max tokens and temperature adjustment**
    - **Issue:** LLM was initialized with insufficient or inappropriate parameters.
    - **Fix:** Adjusted `max_tokens=512` and `temperature=0.7` for balanced responses.

12. **Swagger UI usability**
    - **Issue:** Users couldn’t test endpoints easily without multipart support.
    - **Fix:** Added full FastAPI documentation, verified `/docs` works correctly with file uploads.

13. **Improved Agent Backstories**
    - **Issue:** Backstories were missing or generic, affecting structured responses.
    - **Fix:** Added clear, role-specific backstories for all agents (Financial Analyst, Verifier, Investment Advisor, Risk Assessor).

14. **Task definition consistency**
    - **Issue:** `analyze_financial_document` task description was inconsistent with agent and tool usage.
    - **Fix:** Updated task description and expected output to match the agents’ responsibilities.

15. **General code cleanup**
    - Removed unused imports.
    - Standardized naming across `agents.py`, `tools.py`, and `main.py`.
    - Added docstrings and comments for clarity.

---

## Setup Instructions

1. **Clone the repository**
```bash
git clone <your_repo_url>
cd financial-document-analyzer


```bash
# Create virtual environment
python3 -m venv .venv

source .venv/bin/activate


```bash
# install dependencies
pip install --upgrade pip

pip install -r requirements.txt

Add Environment Variables

```bash
# Run the server
uvicorn main:app --reload

API Documentation

GET / – Health check
```bash
Returns: { "message": "Financial Document Analyzer API is running" }

POST /analyze – Analyze financial documents
Parameters:
file (multipart/form-data, required) – PDF file to analyze
query (form field, optional) – Custom analysis query


Response:
```bash
{
  "status": "success",
  "query": "Analyze this financial document for investment insights",
  "analysis": "<structured financial analysis text>",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}


1. Usage Instructions

Analyze a financial document
Use the Swagger UI /analyze endpoint.
Upload a PDF file and optionally add a query.
Response includes:
Status
Original query
Structured financial analysis
Processed file name

2. Example cURL request

```bash
curl -X POST "http://127.0.0.1:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@TSLA-Q2-2025-Update.pdf;type=application/pdf" \
  -F "query=Analyze this financial document for investment insights"





