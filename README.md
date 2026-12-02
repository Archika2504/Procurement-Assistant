# Procurement Assistant

An AI-powered procurement assistant. Employees describe what they need in plain English, and the assistant creates and tracks procurement requests, checks them against company policy (RAG over policy PDFs), and runs compliance checks, all through a FastAPI backend and a MySQL database.

## Features

- **Conversational interface:** a terminal chat powered by OpenAI function calling (`gpt-4o-mini`) with conversation memory.
- **29 tools exposed to the LLM:** CRUD for procurement requests, departments, users, vendors, approvals and quotations, plus compliance checks, procurement summaries and policy search.
- **Policy RAG:** the three policy PDFs in `policies/` (procurement, approval, vendor management) are chunked, embedded with `text-embedding-3-small` and stored in a **FAISS** index. The assistant retrieves the relevant clauses to answer policy questions.
- **Compliance engine:** checks a request against value-based rules (required approver, number of quotations, procurement review, business justification) and stores the result.
- **Calculators:** total cost, GST, annual subscription cost and budget utilisation.
- **REST API:** every tool calls the FastAPI service over HTTP, so the chat agent and any other client use the same business logic.
- **Database migrations:** SQLAlchemy models with Alembic migrations.

## Architecture

```
User ──► Chat (llm/service.py) ──► OpenAI (function calling)
                │                         │
                │               tool call │ (e.g. create_procurement_request)
                ▼                         ▼
        tools/*.py ──HTTP──► FastAPI routes ──► SQLAlchemy ──► MySQL
                │
                └─ search_policy ──► FAISS index ◄── policy PDFs (rag/)
```

## Tech stack

Python 3.12 · FastAPI · SQLAlchemy · Alembic · MySQL (PyMySQL) · OpenAI API · LangChain · FAISS · pypdf · uv

## Project structure

```
src/procurement_assistant/
├── main.py            # FastAPI app and router registration
├── routes/            # REST endpoints (procurement, vendors, approvals, compliance, ...)
├── schemas/           # Pydantic request/response models
├── database/          # SQLAlchemy models and connection
├── llm/               # OpenAI client, system prompt, chat loop and tool dispatch
├── tools/             # Tool functions and JSON tool definitions for the LLM
├── rag/               # PDF loading, chunking, embeddings, FAISS search
└── api/               # HTTP client the tools use to call the API
policies/              # Source policy PDFs
alembic/               # Database migrations
```

## Getting started

### Prerequisites
- Python 3.12+ and [uv](https://docs.astral.sh/uv/)
- A running MySQL server
- An OpenAI API key

### Setup

```bash
git clone https://github.com/Archika2504/Procurement-Assistant.git
cd Procurement-Assistant
uv sync
```

Copy `.env.example` to `.env` and fill it in (never commit `.env`):

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=procurement
DB_USER=your_user
DB_PASSWORD=your_password
OPENAI_API_KEY=your_openai_key
```

Create the database, then apply the migrations:

```bash
mysql -u your_user -p -e "CREATE DATABASE procurement;"
uv run alembic upgrade head
```

Build the policy index (a prebuilt one is in `vector_store/`; rebuild after changing the PDFs):

```bash
uv run build-policy-index
```

### Run

Start the API (interactive docs at http://localhost:8000/docs, health check at `/health`):

```bash
uv run uvicorn procurement_assistant.main:app --reload
```

In a second terminal, start the chat assistant:

```bash
uv run procurement-chat
```

Type `clear` to reset the conversation memory, or `quit` to exit.

## Tests

```bash
uv run pytest
```

## Example prompts

- "Create a procurement request for 10 laptops at 60,000 each for the Engineering department."
- "Is this request compliant? What approval does it need?"
- "What does the vendor management policy say about onboarding new vendors?"
- "Calculate 18% GST on 4,50,000."

## Author

Archika Karan · [GitHub](https://github.com/Archika2504)
