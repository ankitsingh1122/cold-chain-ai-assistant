# Cold Chain Logistics — AI Assistant

End-to-end agentic AI dispatch console built with **LangGraph (ReAct)**, bridging spatial **SQL Server** fleet telemetry, live weather APIs, and **Vector RAG** SOP rulebooks to help prevent cargo spoilage.

## Key Features
- **LangGraph ReAct Agent:** Orchestrates tool calls across fleet telemetry, weather checks, and SOP retrieval.
- **SQL Server Spatial Telemetry:** Queries live/historical route, container temperature, and fleet location data.
- **Vector RAG SOP Rulebooks:** Retrieves relevant standard operating procedures for temperature-excursion handling.
- **Role-Based Access & Audit Trail:** Streamlit UI enforcing role-based DB permissions with an immutable SQL audit log for LLM tool calls.
- **CI/CD Deployment:** Automated deployment pipeline targeting AWS EC2 via GitHub Actions.

## Tech Stack
Python | LangGraph | ReAct Agents | SQL Server | Vector RAG | Streamlit | GitHub Actions | AWS EC2

## Project Structure
- app.py — Streamlit dispatch console UI
- agent.py — LangGraph ReAct workflow & tool definitions
- db.py — SQL Server / SQLite connectors, RBAC & audit logging
- rag_sop.py — SOP ingestion & vector retrieval pipeline
- requirements.txt — Python dependencies
- .env.example — Environment variable template

## Setup
Install dependencies from requirements.txt, configure environment variables (.env) for your LLM API, weather API, and SQL Server, then run streamlit run app.py.
