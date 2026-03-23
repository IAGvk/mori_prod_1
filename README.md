# MORI — AI Strategy Recommendations Tool

> **Internal tool for generating AI-first strategy recommendations**, guiding personas (e.g. Executive Managers) through a structured multi-step workflow that leverages Azure OpenAI (GPT-4 Turbo) to produce actionable AI application roadmaps and exportable PowerPoint decks.

---

## Table of Contents

- [What This Tool Does](#what-this-tool-does)
- [Architecture Overview](#architecture-overview)
- [Workflow / Pipeline Steps](#workflow--pipeline-steps)
- [Branch Guide](#branch-guide)
- [Tech Stack](#tech-stack)
- [Folder Structure](#folder-structure)
- [Key Code References](#key-code-references)
- [Setup & Running](#setup--running)

---

## What This Tool Does

MORI is a **guided, multi-step AI strategy builder**. A user (persona) inputs their business context — role, vertical, strategic focus areas — and the tool progressively builds out:

1. **Linked AI Value Areas** — GPT identifies which value areas (e.g. Operational Efficiency, Customer Value, Decision Intelligence) are relevant to the user's strategy.
2. **AI Opportunities** — For each selected value area, GPT generates concrete AI opportunity statements aligned with the business context.
3. **AI Application Strategy** — GPT proposes specific AI application types (Personal Assistants, Content Workers, Customer Service Delivery, etc.) mapped to a Risk-vs-Impact graph and Horizon classification (FY24-30).
4. **AI Responsible Use & Risk Assessment** — Each application is scored through two risk matrices (Information Exposure vs Sensitivity, and Specialisation vs Application Type) producing risk ratings and reasoning.
5. **Tech Enablement Quadrant Mapping** — Applications are mapped to one of 4 tech enablement quadrants (Enterprise Apps, Specialised Copilot, Low-Code Agents, Multi-tenanted Copilot).
6. **Enablement Route** — Final recommendation of Deploy / Shape / Compose route, with suggested reusable tools (MS Copilot, GitHub Copilot, CASI, LUMI, etc.).
7. **PPT Export** — All results are compiled into a branded PowerPoint presentation generated from a template.

Each step calls Azure OpenAI with structured prompts, validates the JSON response, and stores intermediate results per-user on disk.

---

## Architecture Overview

```
┌─────────────────────┐         ┌──────────────────────────────┐
│   React Frontend    │  HTTP   │     FastAPI Backend           │
│   (Port 3000)       │◄───────►│     (Port 8000)              │
│                     │         │                              │
│  Pages:             │         │  main.py  → API endpoints    │
│  BusinessContext    │         │  utils/                      │
│  LinkedAIValue      │         │   ├─ segment_prompts.py      │
│  AIStrategy         │         │   ├─ segment_outputs.py      │
│  AIResponsibleUse   │         │   ├─ gpt_utils.py            │
│  AITechEnablement   │         │   ├─ fe_utils.py             │
│                     │         │   └─ signup.py               │
└─────────────────────┘         └──────────┬───────────────────┘
                                           │
                                           ▼
                                ┌──────────────────────┐
                                │  Azure OpenAI        │
                                │  (GPT-4 Turbo)       │
                                │  via LangChain       │
                                └──────────────────────┘
```

- **Frontend** → React 18 + TailwindCSS SPA; pages follow the pipeline steps; uses Axios to call backend.
- **Backend** → FastAPI; orchestrates GPT calls via LangChain `AzureChatOpenAI`; persists all intermediate JSON to disk under `backend/jsons/{user_id}/`.
- **Auth** → Simple email/password signup & login (no hashing — prototype only). User ID passed as `User_id` header on every request.
- **Azure OpenAI** → Authenticated via `DefaultAzureCredential` (Azure CLI token). Token auto-refreshes. Two model instances (main + JSON validator) initialised at module load.

---

## Workflow / Pipeline Steps

The backend exposes endpoints that map 1:1 to the frontend pages. Each step feeds the next:

| Step | Frontend Page             | Backend Endpoint              | What Happens                                                                                                                             |
| ---- | ------------------------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| 0    | Login / Signup            | `POST /login`, `POST /signup` | User auth; folders created from `default_folders/` template                                                                              |
| 1    | Business Context          | `POST /save-business-context` | User submits persona + focus areas → GPT identifies relevant **value areas** → returns suggestion list                                   |
| 2    | Linked AI Value           | `POST /save-suggestions`      | User selects/refines value areas with examples → GPT generates **2 opportunity statements per value area**                               |
| 3    | AI Strategy               | `GET /fetch-ai-strategy`      | GPT proposes **AI applications** (type, horizon, risk/impact) for each opportunity → user selects which to proceed with                  |
| 3b   | AI Strategy (save)        | `POST /save-ai-strategy`      | Saves user's selected applications                                                                                                       |
| 4    | AI Responsible Use        | `GET /fetch-ai-use`           | GPT assesses **risk ratings** for each selected app via two risk matrices (info exposure × sensitivity, specialisation × operation type) |
| 5    | AI Tech Enablement        | `GET /fetch-tech-reasoning`   | GPT maps each app to a **tech enablement quadrant** (Q1-Q4)                                                                              |
| 5b   | AI Tech Enablement (save) | `POST /save-tech-reasoning`   | User answers tech questions → GPT determines **enablement route** (Deploy / Shape / Compose) with reusable tool suggestions              |
| 6    | Result / PPT Export       | `POST /generate-ppt`          | Generates a **branded PPTX** from template with app summaries, and streams it as download                                                |

### Data Flow Per User

```
backend/jsons/{user_id}/
  ├── input/           ← User submissions (business_context, selections, answers)
  ├── gpt_output/      ← Raw GPT responses (opportunities, ai_use, tech_quad, final_result)
  └── output/          ← Transformed data for frontend consumption + PPT data
```

---

## Branch Guide

| Branch                                       | Description                                                                                                                | Key Difference                    |
| -------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| **`signup-flow-gpt`** (current, recommended) | Full multi-user flow with signup/login, per-user data isolation, template-based PPT generation, complete pipeline          | Production-ready version          |
| **`gpt_branch`**                             | Earlier single-user prototype; flat folder structure (`jsons/input/`, `jsons/output/`), inline PPT slide creation, no auth | Simpler but lacks user management |
| **`main`**                                   | Initial commit only                                                                                                        | —                                 |

Both branches share the **same core AI pipeline** (prompt templates, GPT orchestration, value area → opportunity → application → risk → quadrant → enablement route). The `signup-flow-gpt` branch is the evolution of `gpt_branch` with:
- User authentication and per-user data directories
- PPT generation from a branded `.pptx` template instead of programmatic slide building
- Cleaner separation of concerns across utility modules
- Additional output transformations for the frontend

**For any new work, use `signup-flow-gpt` as the base.**

---

## Tech Stack

| Layer            | Technology                                | Version      |
| ---------------- | ----------------------------------------- | ------------ |
| Frontend         | React (CRA)                               | 18.x         |
| Styling          | TailwindCSS                               | 3.4          |
| Routing          | react-router-dom                          | 6.x          |
| HTTP Client      | Axios                                     | 1.7          |
| Backend          | FastAPI + Uvicorn                         | 0.114 / 0.30 |
| AI/LLM           | LangChain + AzureChatOpenAI (GPT-4 Turbo) | —            |
| Auth Provider    | Azure DefaultAzureCredential (CLI-based)  | —            |
| PPT Generation   | python-pptx                               | 1.0.2        |
| Containerisation | Docker + Docker Compose                   | —            |

---

## Folder Structure

```
/project-root
├── README.md
├── docker-compose.yml
│
├── backend/
│   ├── Dockerfile
│   ├── main.py                          # FastAPI app — all API endpoints
│   ├── ppt.py                           # Legacy slide creation helpers
│   ├── requirements.txt
│   ├── pip.conf
│   ├── jsons/                           # Per-user runtime data store
│   │   ├── default_folders/             # Template copied for each new user
│   │   │   ├── input/
│   │   │   ├── output/
│   │   │   └── gpt_output/
│   │   ├── users/users.json             # User registry
│   │   └── {user_id}/                   # Created per user on signup
│   │       ├── input/
│   │       ├── output/
│   │       └── gpt_output/
│   └── utils/
│       ├── gpt_utils.py                 # Azure OpenAI model init, invoke, JSON validation
│       ├── segment_prompts.py           # All GPT prompt templates & reference data
│       ├── segment_outputs.py           # Orchestration — calls GPT for each pipeline step
│       ├── fe_utils.py                  # JSON transforms for frontend + PPT builder
│       └── signup.py                    # User ID generation & folder scaffolding
│
└── frontend/
    ├── Dockerfile
    ├── package.json
    └── src/
        ├── App.jsx                      # Router — defines page flow
        ├── context/AppContext.jsx        # React context for shared state
        ├── hooks/useAxios.jsx            # Axios wrapper (GET/POST to localhost:8000)
        ├── Pages/
        │   ├── LogIn.jsx
        │   ├── SignUp.jsx
        │   ├── BusinessContext.jsx       # Step 1 — persona + focus areas
        │   ├── LinkedAIValue.jsx         # Step 2 — value area selection
        │   ├── AIStrategy.jsx            # Step 3 — AI application proposals
        │   ├── AIResponsibleUse.jsx      # Step 4 — risk assessment review
        │   └── AITechEnablement.jsx      # Step 5 — quadrant + enablement route
        ├── components/
        │   ├── Result/                   # Result cards, PPT download
        │   ├── Suggestions/              # Value area suggestion UI
        │   ├── Chat/                     # Chat-style interaction components
        │   ├── SideBar/                  # Navigation sidebar
        │   └── Breadcrumb/               # Step breadcrumb with PPT download
        └── assets/ppts/                  # Static reference PPT files per step
```

---

## Key Code References

| What                      | File                                                                         | Notes                                                                               |
| ------------------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| All API endpoints         | [`backend/main.py`](backend/main.py)                                         | FastAPI routes — save/fetch for each step, PPT generation, auth                     |
| GPT prompt templates      | [`backend/utils/segment_prompts.py`](backend/utils/segment_prompts.py)       | Contains all prompt strings, sample I/O, reference matrices, value area definitions |
| GPT orchestration         | [`backend/utils/segment_outputs.py`](backend/utils/segment_outputs.py)       | Calls GPT per pipeline step; uses LangChain `PromptTemplate`                        |
| Azure OpenAI setup        | [`backend/utils/gpt_utils.py`](backend/utils/gpt_utils.py)                   | Model init with `DefaultAzureCredential`, token refresh, JSON validation loop       |
| Frontend-ready transforms | [`backend/utils/fe_utils.py`](backend/utils/fe_utils.py)                     | Converts GPT output into frontend-consumable JSON + builds PPT slides               |
| User management           | [`backend/utils/signup.py`](backend/utils/signup.py)                         | ID generation, folder scaffolding from `default_folders/`                           |
| Frontend routing          | [`frontend/src/App.jsx`](frontend/src/App.jsx)                               | React Router page flow                                                              |
| API client                | [`frontend/src/hooks/useAxios.jsx`](frontend/src/hooks/useAxios.jsx)         | Axios wrapper; base URL `http://localhost:8000/`                                    |
| Shared state              | [`frontend/src/context/AppContext.jsx`](frontend/src/context/AppContext.jsx) | React context for suggestions, user details                                         |

---

## Setup & Running

### Prerequisites

- Python 3.9+
- Node.js 18.18+
- Azure CLI logged in (`az login`) with access to the Azure OpenAI endpoint
- Docker & Docker Compose (optional, for containerised run)

### Local Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload     # starts on :8000
```

**Frontend:**
```bash
cd frontend
npm install
npm start                     # starts on :3000
```

### Docker

**Individual containers:**
```bash
# Backend
cd backend
docker build -t backend:latest .
docker run -idt -p 8000:8000 backend:latest

# Frontend
cd frontend
docker build -t frontend:latest .
docker run -idt -p 3000:3000 frontend:latest
```

**Docker Compose (recommended):**
```bash
docker-compose up --build
```

> **Note:** The `docker-compose.yml` maps your local `~/.azure/` credentials into the backend container for Azure OpenAI authentication. Ensure you have run `az login` locally before starting containers.

---

## Environment / Configuration

| Config                | Location                                                                             | Description                                                                               |
| --------------------- | ------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------- |
| Azure OpenAI endpoint | [`backend/utils/gpt_utils.py`](backend/utils/gpt_utils.py) — `AzureDeploymentConfig` | Defaults to `https://payg-kar-d-r1-oai.openai.azure.com`, deployment `default-gpt4-turbo` |
| Env var prefix        | `vk_`                                                                                | Override endpoint/deployment via `vk_azure_endpoint`, `vk_deployment_name`, etc.          |
| Frontend API base URL | [`frontend/src/hooks/useAxios.jsx`](frontend/src/hooks/useAxios.jsx)                 | Hardcoded to `http://localhost:8000/`                                                     |
| PPT Template          | [`backend/utils/mori_template_2.pptx`](backend/utils/mori_template_2.pptx)           | Branded slide master used for PPT generation                                              |


