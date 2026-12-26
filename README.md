# ❄️ Cold-Chain AI Assistant

**Autonomous AI Dispatch Console** powered by **LangGraph ReAct agents**, **SQL Server telemetry**, **Vector RAG SOPs**, and **Streamlit**—deployed on **AWS EC2** with automated **GitHub Actions CI/CD**.

`🐍 Python 3.10+` · `🦜 LangGraph (ReAct)` · `🎈 Streamlit` · `🗄️ SQL Server` · `☁️ AWS EC2` · `⚙️ GitHub Actions`

---

## 🚨 Problem Statement

Cold-chain logistics operators managing temperature-sensitive pharmaceuticals, biologics, and perishables face constant risk of **temperature excursions**. When a refrigerated truck or cold-storage unit drifts outside its safe thermal threshold, dispatchers must:
1. Quickly query live fleet telemetry and spatial shipment status.
2. Cross-reference complex Standard Operating Procedures (SOPs) for excursion severity, quarantine rules, and escalation steps.
3. Execute timely triage decisions before cargo spoilage occurs.

Manual correlation across SQL dashboards and static PDF SOP manuals introduces delays and human error. **Cold-Chain AI Assistant** automates this workflow by uniting real-time SQL Server telemetry with Vector RAG-based SOP retrieval inside a single autonomous ReAct agent console.

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    U[User / Dispatcher] --> SC[Streamlit Console]
    SC --> AG[LangGraph ReAct Agent]
    AG --> SQL[(SQL Server Telemetry)]
    AG --> VEC[(Vector Store SOPs)]
    AG --> LLM[LLM Backend]
```

---

## ✨ Key Features

- **Autonomous ReAct Reasoning:** Powered by LangGraph to dynamically plan tool calls, query databases, and synthesize actionable dispatch guidance.
- **Live SQL Server Telemetry:** Queries real-time fleet temperatures, vehicle locations, and excursion alerts directly from SQL Server.
- **Vector RAG SOP Triage:** Retrieves relevant sections of cold-chain Standard Operating Procedures to recommend compliant remediation steps.
- **Interactive Streamlit Console:** Clean operator-facing UI for natural-language queries, telemetry inspection, and rapid incident response.
- **Production CI/CD Deployment:** Automated testing and deployment pipeline to AWS EC2 via GitHub Actions.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Agent Orchestration** | LangGraph (ReAct) | Multi-step reasoning & tool execution |
| **Frontend UI** | Streamlit | Interactive dispatch console |
| **Telemetry Database** | Microsoft SQL Server | Fleet, spatial, & temperature sensor data |
| **Knowledge Retrieval** | Vector Store (RAG) | Semantic search over cold-chain SOPs |
| **Language** | Python 3.10+ | Core application & integration logic |
| **Cloud & CI/CD** | AWS EC2 & GitHub Actions | Hosting & automated deployment |

---

## 🚀 Quickstart (Local Setup)

1. **Clone the repository**
   ```bash
   git clone https://github.com/ankitsingh1122/cold-chain-ai-assistant
   cd cold-chain-ai-assistant
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Update .env with your LLM API keys and SQL Server connection credentials
   ```

5. **Run the Streamlit application**
   ```bash
   streamlit run app.py
   ```

---

## 📁 Project Structure

```text
cold-chain-ai-assistant/
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules
├── README.md           # Project documentation
├── agent.py            # LangGraph ReAct agent & tool orchestration
├── app.py              # Streamlit dispatch console entrypoint
├── db.py               # SQL Server telemetry connection & queries
├── rag_sop.py          # Vector store indexing & SOP retrieval pipeline
└── requirements.txt    # Python dependencies
```

---

## 🗺️ Roadmap

- [x] LangGraph ReAct agent integration with SQL Server telemetry
- [x] Vector RAG pipeline for cold-chain SOP triage
- [x] Streamlit dispatch console & AWS EC2 deployment via GitHub Actions
- [ ] Real-time webhook/SMS alerting for critical temperature excursions
- [ ] Predictive excursion forecasting using historical sensor time-series
- [ ] Role-based access control (RBAC) for fleet dispatchers and QA teams

---

## 📬 Contact

**Ankit Kumar Singh**
- **LinkedIn:** https://www.linkedin.com/in/ankit-singh-122862223/
- **Email:** ankitsinghking1234@gmail.com
- **GitHub:** https://github.com/ankitsingh1122
