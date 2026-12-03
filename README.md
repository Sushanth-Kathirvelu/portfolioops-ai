# PortfolioOps AI

**AI-powered business operations and automation platform for multi-company portfolio management.**

PortfolioOps AI is an independent software engineering project exploring how AI agents can simplify business operations across multiple companies through natural-language interactions, structured data retrieval, and controlled workflow automation.

The goal is to build a platform where users can ask business questions, retrieve relevant operational and financial information, and initiate actions through secure, auditable workflows.

> **Project status:** In development. This repository currently contains the initial FastAPI foundation and mock invoice data. Additional capabilities will be implemented incrementally.

## Problem Statement

Managing operations across multiple companies often requires accessing different systems, manually consolidating information, and coordinating follow-up actions.

PortfolioOps AI aims to simplify these workflows by providing a unified interface for querying business data and automating routine operational tasks.

For example:

"Show me overdue invoices across our companies and create follow-up tasks for invoices that are more than 30 days overdue."

The intended workflow is to retrieve invoice data, apply deterministic business rules, propose follow-up actions, request human approval, and execute approved actions.

## Planned Capabilities

- **Natural-language interaction:** Understand business requests using an AI-powered interface.
- **Financial data retrieval:** Retrieve and filter invoices across multiple portfolio companies.
- **Business logic execution:** Calculate outstanding balances and identify overdue invoices using deterministic Python logic.
- **Workflow automation:** Generate and execute operational follow-up tasks.
- **Human-in-the-loop approvals:** Require approval before executing sensitive business actions.
- **Audit logging:** Maintain records of approvals and executed actions.
- **AI usage monitoring:** Track token consumption and estimated model costs.
- **Tool integration:** Explore MCP-based integrations for connecting AI agents to external services.

## Architecture

The target architecture will evolve toward the following structure:

```text
                  User Interface
                        |
                        v
                   FastAPI Backend
                        |
                        v
                AI Agent Orchestrator
                    (LangGraph)
                        |
             +----------+----------+
             |          |          |
             v          v          v
          Finance    Operations   Business
           Tools       Tools      Services
             |          |          |
             +----------+----------+
                        |
                        v
              Permission & Approval
                      Layer
                        |
                        v
               External Integrations
                        |
                        v
                  PostgreSQL
```

*Note: This represents the planned architecture, not the fully implemented system.*

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, FastAPI |
| Data validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| AI orchestration | LangGraph |
| AI models | OpenAI API |
| Tool integration | Model Context Protocol (MCP) |
| Testing | Pytest, HTTPX |
| Containerization | Docker |
| User interface | Streamlit |

Technologies will be introduced incrementally as the project develops.

## Project Structure

```text
portfolioops-ai/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── api/
│   ├── services/
│   ├── agents/
│   └── tools/
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- Git

### 1. Clone the repository

```bash
git clone https://github.com/Sushanth-Kathirvelu/portfolioops-ai.git
cd portfolioops-ai
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the FastAPI application

```bash
python -m uvicorn app.main:app --reload
```

### 6. Explore the API

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## Development Roadmap

- [x] Initial Python project structure
- [x] FastAPI application setup
- [x] Mock invoice data and API endpoints
- [x] Invoice filtering and overdue calculations
- [ ] PostgreSQL database integration
- [ ] Database models and CRUD operations
- [ ] AI agent orchestration using LangGraph
- [ ] Business tool integration using MCP
- [ ] Human approval and permission controls
- [ ] Audit logging and execution history
- [ ] LLM usage and cost monitoring
- [ ] Automated testing and evaluation
- [ ] Dockerization and final demonstration

## Engineering Principles

The project is being developed around a few key principles:

- **Deterministic business logic:** Financial calculations and critical business rules should be handled by conventional application code.
- **Controlled AI autonomy:** AI agents should propose and orchestrate actions, while sensitive operations require explicit authorization.
- **Security and permissions:** Access to business data and operations should follow clearly defined permissions.
- **Observability:** AI decisions, tool executions, and operational changes should be traceable.
- **Maintainability:** Build modular, testable components with clear separation of responsibilities.

## Disclaimer

PortfolioOps AI is an independent learning and portfolio project. It uses mock business data and is not intended for production financial operations.