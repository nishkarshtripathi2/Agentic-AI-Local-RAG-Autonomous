# Agentic-AI-Local-RAG-Autonomous 🤖🔒

An autonomous, lightweight, and production-ready **Retrieval-Augmented Generation (RAG)** pipeline designed to safely extract enterprise insights from unstructured local knowledge bases and synthesize structured technical intelligence reports using the **Google Gemini 2.5 Pro/Flash** ecosystem.

This architecture completely bypasses heavy orchestration frameworks, significantly reducing memory overhead, latency clashing, and pipeline complexity while implementing industry-standard security boundaries.

---

## 🛠️ Tech Stack & Architecture

* **Language & Runtime:** Python 3.10+ / 3.14 (Optimized Workspace)
* **LLM Core Engine:** Google Gemini (`gemini-2.5-flash`) via LangChain Interface
* **Orchestration & Data Flow:** Native programmatic File System Extraction
* **Security Framework:** Isolated Environment Configuration (`python-dotenv`)

---

## 📂 Repository Structure

```text
Agentic-AI-RAG-Project/
│
├── knowledge_base/
│   └── company_info.txt      # Target internal data structure (Shop-Easy Platform)
│
├── .env                      # LOCAL ONLY (Secure credentials storage - Git Ignored)
├── .gitignore                # Production security manifest rules
├── rag_agent_project.py      # Core execution script & analytical engine
└── README.md                 # Project documentation layout