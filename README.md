# Admita AI

**Agentic education guidance platform for Indian students** — college discovery, scholarship matching, exam planning, admission tracking, and proactive workflow notifications powered by LangGraph multi-agent orchestration, RAG, and MCP tool integration.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [LangGraph Agent Flow](#langgraph-agent-flow)
- [Agent Handoff Sequence](#agent-handoff-sequence)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Environment Variables](#environment-variables)
- [API Reference](#api-reference)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Production Notes](#production-notes)

---

## Overview

Admita AI helps students navigate the Indian higher-education landscape with an AI counsellor that:

1. **Routes** queries to specialist agents (college, scholarship, exam, admission, course) via an LLM supervisor.
2. **Executes** ReAct tool loops against live database records, vector search (RAG), and MCP microservices.
3. **Synthesizes** a grounded answer from agent findings and retrieved knowledge.
4. **Pauses** for human approval before finalising recommendations (human-in-the-loop).
5. **Replans** dynamically when a student rejects a draft answer.
6. **Automates** deadline reminders and weekly guidance via scheduled workflows.

---

## Features

| Area | Capability |
|------|------------|
| **Multi-agent AI** | LangGraph state machine with LLM-driven routing and sequential agent-to-agent handoffs |
| **ReAct tools** | Per-agent tool subsets — DB queries, Qdrant RAG, MCP HTTP services |
| **RAG** | LangChain + Qdrant vector store with OpenAI or local HuggingFace embeddings |
| **Human-in-the-loop** | Graph interrupt before final answer; approve / reject + feedback via API |
| **MCP integration** | College, scholarship, and admission tool servers backed by PostgreSQL/SQLite |
| **Workflows** | APScheduler cron — scholarship deadlines, exam reminders, admission tracking, weekly LLM digest |
| **Student dashboard** | Next.js UI — profile, colleges, scholarships, exams, admissions, AI recommendations |
| **Auth** | JWT registration/login with bcrypt password hashing |

---

## System Architecture

```mermaid
flowchart TB
    subgraph Client["Client Layer"]
        UI["Next.js Frontend<br/>localhost:3000"]
    end

    subgraph API["API Layer"]
        FAST["FastAPI Backend<br/>localhost:8000"]
    end

    subgraph AI["AI Orchestration"]
        LG["LangGraph State Machine"]
        SUP["Supervisor<br/>LLM Routing"]
        AGT["Specialist Agents<br/>ReAct + Handoffs"]
        RAG["RAG Retrieval"]
        SYN["LLM Synthesis"]
        HITL["Human Review<br/>Interrupt"]
        LG --> SUP --> AGT --> RAG --> SYN --> HITL
    end

    subgraph Data["Data Layer"]
        DB[("PostgreSQL / SQLite")]
        QD[("Qdrant<br/>Vector Store")]
        RD[("Redis")]
    end

    subgraph MCP["MCP Tool Servers"]
        MCP_C["College :8001"]
        MCP_S["Scholarship :8002"]
        MCP_A["Admission :8003"]
        MCP_E["Email :8004"]
        MCP_N["Notification :8005"]
    end

    subgraph LLM["LLM Providers"]
        OAI["OpenAI"]
        GEM["Google Gemini"]
        OLL["Ollama (local)"]
    end

    subgraph Jobs["Automation"]
        CRON["APScheduler<br/>Daily Workflows"]
    end

    UI -->|REST + JWT| FAST
    FAST --> LG
    AGT --> DB
    AGT --> QD
    AGT --> MCP_C & MCP_S & MCP_A
    RAG --> QD
    SUP & SYN & AGT --> OAI & GEM & OLL
    FAST --> DB
    FAST --> RD
    CRON --> DB
    CRON --> FAST
```

---

## LangGraph Agent Flow

The core intelligence pipeline is a compiled LangGraph `StateGraph` with checkpointing for human-in-the-loop resume.

```mermaid
stateDiagram-v2
    [*] --> supervisor: User query

    supervisor --> agent_handoff: LLM selects agent chain
    agent_handoff --> agent_handoff: Next specialist\n(ReAct + tools)
    agent_handoff --> rag: All agents complete

    rag --> synthesize: Vector search\n(Qdrant)
    synthesize --> human_review: HITL enabled
    synthesize --> [*]: HITL disabled

    human_review --> [*]: Approved
    human_review --> supervisor: Rejected\n(replan)
    supervisor --> agent_handoff: New routing plan
```

### Graph nodes

| Node | Responsibility |
|------|----------------|
| `supervisor` | LLM parses query + profile; returns ordered agent list (`college`, `scholarship`, `exam`, `admission`, `course`) |
| `agent_handoff` | Runs one ReAct agent per iteration; passes prior outputs as handoff context |
| `rag` | Multi-collection similarity search over ingested documents |
| `synthesize` | LLM merges agent outputs, handoff chain, and RAG chunks into a draft answer |
| `human_review` | Interrupt point — waits for `POST /agents/resume` with approve/reject |

---

## Agent Handoff Sequence

Each specialist agent receives the full handoff chain from prior agents and uses a scoped tool set.

```mermaid
sequenceDiagram
    participant U as Student
    participant API as FastAPI
    participant G as LangGraph
    participant S as Supervisor (LLM)
    participant C as College Agent
    participant Sch as Scholarship Agent
    participant R as RAG
    participant Syn as Synthesizer

    U->>API: POST /agents/execute {query}
    API->>G: run_agent_graph()
    G->>S: Route query
    S-->>G: ["college", "scholarship"]

    G->>C: ReAct loop (DB + MCP + RAG tools)
    C-->>G: College findings

    G->>Sch: Handoff + prior findings
    Sch-->>G: Scholarship matches

    G->>R: Vector search
    R-->>G: Context chunks

    G->>Syn: Merge all outputs
    Syn-->>G: Draft answer

    alt Human-in-the-loop
        G-->>API: needs_review: true
        API-->>U: Draft + thread_id
        U->>API: POST /agents/resume {approved}
        API->>G: resume_agent_graph()
    end

    G-->>API: Final answer
    API-->>U: Recommendation saved
```

### Specialist agents and tools

| Agent | Tools |
|-------|-------|
| **College** | `list_colleges`, `get_college_details`, `knowledge_base_search`, `mcp_college_search` |
| **Scholarship** | `list_scholarships`, `knowledge_base_search`, `mcp_scholarship_lookup` |
| **Exam** | `list_exams`, `knowledge_base_search` |
| **Admission** | `my_admissions`, `mcp_admission_track`, `list_colleges` |
| **Course** | `list_colleges`, `get_college_details`, `knowledge_base_search` |

---

## Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Frontend** | Next.js 15, React, TypeScript, TanStack Query, Zustand, Tailwind CSS |
| **Backend** | FastAPI, SQLAlchemy, Pydantic v2, JWT (python-jose), passlib/bcrypt |
| **AI / Agents** | LangChain, LangGraph, LangChain-OpenAI, LangChain-Google-GenAI, LangChain-Qdrant |
| **Embeddings** | OpenAI `text-embedding-3-small` or HuggingFace `all-MiniLM-L6-v2` |
| **Vector DB** | Qdrant |
| **Relational DB** | SQLite (dev) / PostgreSQL (production) |
| **Cache** | Redis |
| **Scheduling** | APScheduler |
| **MCP** | Standalone FastAPI microservices per domain |
| **Containers** | Docker Compose |

---

## Prerequisites

- **Python** 3.11+
- **Node.js** 18+
- **Docker** (optional — for Postgres, Redis, Qdrant, full stack)
- **LLM API key** — OpenAI or Google Gemini (or local Ollama)

---

## Quick Start

### Option A — Local development (SQLite, zero-config DB)

**1. Clone and configure environment**

```bash
cp .env.example .env
```

Edit `.env` and set at least one LLM key:

```env
OPENAI_API_KEY=sk-your-key-here
DATABASE_URL=sqlite:///./admita.db
```

**2. Backend**

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate
pip install -r requirements.txt

# macOS / Linux
source venv/bin/activate
pip install -r requirements.txt

uvicorn app.main:app --reload --port 8000
```

**3. Frontend**

```bash
cd frontend
npm install
npm run dev
```

Open **[http://localhost:3000](http://localhost:3000)**

**Demo account:** `student@admita.ai` / `password123`

**4. Optional — Qdrant for vector RAG**

```bash
docker compose up -d qdrant
```

---

### Option B — Docker (full stack)

```bash
cp .env.example .env
# Add OPENAI_API_KEY or GOOGLE_API_KEY to .env

docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| API docs | http://localhost:8000/docs |
| Qdrant | http://localhost:6333 |

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DATABASE_URL` | `sqlite:///./admita.db` | SQLAlchemy connection string |
| `JWT_SECRET` | — | Secret for signing access tokens (change in production) |
| `OPENAI_API_KEY` | — | OpenAI API key (recommended) |
| `GOOGLE_API_KEY` | — | Google Gemini API key (alternative) |
| `LLM_PROVIDER` | `auto` | `auto` \| `openai` \| `google` \| `ollama` |
| `HUMAN_IN_THE_LOOP` | `true` | Pause graph for user approval before final answer |
| `QDRANT_URL` | `http://localhost:6333` | Qdrant vector store endpoint |
| `MCP_COLLEGE_URL` | `http://localhost:8001` | College MCP service |
| `MCP_SCHOLARSHIP_URL` | `http://localhost:8002` | Scholarship MCP service |
| `MCP_ADMISSION_URL` | `http://localhost:8003` | Admission MCP service |
| `WORKFLOW_CRON_ENABLED` | `true` | Enable daily automated workflows |
| `WORKFLOW_CRON_HOUR` | `8` | Hour (24h) to run daily workflows |
| `NEXT_PUBLIC_API_URL` | `http://localhost:8000/api/v1` | Frontend API base URL |

See [`.env.example`](.env.example) for the full list.

---

## API Reference

Interactive docs: **http://localhost:8000/docs**

### Health

```
GET /health
```

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/auth/register` | Create account |
| `POST` | `/api/v1/auth/login/json` | Login (JSON body) |
| `GET` | `/api/v1/auth/me` | Current user (JWT required) |

### AI Agents (LangGraph)

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/agents/execute` | Run multi-agent graph on a query |
| `POST` | `/api/v1/agents/resume` | Approve or reject draft (human-in-the-loop) |

**Execute example:**

```json
POST /api/v1/agents/execute
Authorization: Bearer <token>

{ "query": "Which colleges and scholarships fit a PCM student in Tamil Nadu?" }
```

**Resume example:**

```json
POST /api/v1/agents/resume
Authorization: Bearer <token>

{ "thread_id": "<uuid>", "approved": true }
```

### Core resources

| Resource | Endpoints |
|----------|-----------|
| Profile | `GET/POST /api/v1/profile/me` |
| Colleges | `GET/POST /api/v1/colleges/` |
| Scholarships | `GET/POST /api/v1/scholarships/` |
| Exams | `GET/POST /api/v1/exams/` |
| Admissions | `GET/POST /api/v1/admissions/` |
| Recommendations | `GET/POST /api/v1/recommendations/` |
| Notifications | `GET /api/v1/notifications/` |
| Workflows | `GET /api/v1/workflows/`, `POST /api/v1/workflows/execute` |
| Ingestion | `POST /api/v1/ingestion/` |

---

## Project Structure

```
Admita AI/
├── backend/
│   ├── app/
│   │   ├── api/v1/routers/     # REST endpoints
│   │   ├── graph/              # LangGraph state machine
│   │   │   ├── builder.py      # Graph compilation
│   │   │   ├── nodes.py        # Supervisor, handoff, RAG, synthesize, HITL
│   │   │   ├── tools.py        # ReAct tools (DB, RAG, MCP)
│   │   │   ├── runner.py       # Execute + resume
│   │   │   └── state.py        # GraphState TypedDict
│   │   ├── core/               # Config, LLM factory, security
│   │   ├── db/                 # Models, session, seed data
│   │   ├── services/
│   │   │   ├── rag/            # LangChain + Qdrant RAG
│   │   │   ├── mcp/            # In-process MCP + DB queries
│   │   │   └── workflows/      # Automation engines + scheduler
│   │   └── main.py
│   ├── mcp_services/           # Standalone MCP microservices
│   │   ├── college/
│   │   ├── scholarship/
│   │   ├── admission/
│   │   ├── email/
│   │   └── notification/
│   ├── embedding_service/
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── app/                # Next.js pages (dashboard, auth, etc.)
│       ├── features/           # Feature modules (recommendations, etc.)
│       ├── services/api/       # API client hooks
│       └── components/         # UI components
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Testing

```bash
cd backend

# Windows
set PYTHONPATH=.
set DATABASE_URL=sqlite:///./test_admita.db
pytest

# macOS / Linux
PYTHONPATH=. DATABASE_URL=sqlite:///./test_admita.db pytest
```

---

## Production Notes

1. **Database** — Use PostgreSQL (`DATABASE_URL=postgresql+psycopg://...`) and run migrations via Alembic.
2. **Secrets** — Set a strong `JWT_SECRET`; never commit `.env` to version control.
3. **LLM** — Configure `OPENAI_API_KEY` or `GOOGLE_API_KEY`; agents return `503` without a provider.
4. **Qdrant** — Run Qdrant in production for semantic RAG; seed vectors via startup seed or `/api/v1/ingestion/`.
5. **MCP services** — Deploy college/scholarship/admission MCP containers with shared `DATABASE_URL`.
6. **Human-in-the-loop** — Set `HUMAN_IN_THE_LOOP=false` for fully automated responses in batch/API-only use cases.
7. **CORS** — Update `BACKEND_CORS_ORIGINS` to match your frontend domain.

---

## License

Proprietary — Admita AI. All rights reserved.
