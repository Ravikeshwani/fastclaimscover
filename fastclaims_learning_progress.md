# FastClaimsCover — Hands-On Learning & Progress Log

> **Project:** UnderCover / FastClaimsCover Agentic AI Insurance Claims Platform (`c:\Projects\InsuranceClaimAgent`)  
> **Approach:** 100% hand-typed implementation on OpenRouter free models, following production ADLC engineering standards.

---

## Completed Milestones & Key Learnings

### Phase 0 — Workspace Setup, Repo Hygiene & Tooling

- **1. Initialized Git Repository & Clean Branch History (`5651309`, `feff21d`, `50210c0`)**
  - **Learning covered:** Milestone-based Git commits, keeping secrets/build artifacts out of version control, and separating local planning notes from tracked source code.
- **2. Copied Governed Business Assets (`data/` & `context/`)**
  - **Learning covered:** Understanding Forward Deployed Engineer (FDE) domain separation—keeping client-owned claims, policies, customer histories, evaluation benchmarks (`data/evals/`), security red-team cases (`data/security/`), and governed rules (`context/`) separate from engineered application code.
- **3. Configured `.gitignore`, `.env.example`, and Local `.env`**
  - **Learning covered:** Never committing secrets (`.env`, `*.key`, `.venv/`, `*.db`), using `.env.example` as a safe onboarding template, and standardizing environment variable names (`OPENROUTER_API_KEY`, `MODEL_NAME`).
- **4. Set Up Python 3.12+ Environment with `uv` (`pyproject.toml` & `uv.lock`)**
  - **Learning covered:** Modern Python packaging with `uv` (`uv init --bare`, `uv add`, `uv add --dev`) instead of manual `pip`/`requirements.txt`, separating runtime dependencies (`fastapi`, `sqlalchemy`, `langchain`, `langgraph`, `mcp`, `langfuse`) from dev quality tools (`ruff`, `pyright`, `pytest`, `pytest-cov`).
- **5. Added Static Quality Gates in `pyproject.toml`**
  - **Learning covered:** Enforcing automated code standards from Day 0—`ruff` (formatting, import sorting, security rules, complexity limits), `pyright` (static type checking), and `pytest` with an `80%` minimum test coverage gate.
- **6. Configured Root Node & TypeScript Workspace (`package.json`, `tsconfig.json`)**
  - **Learning covered:** Managing a polyglot (Python + React/TS) repo with unified npm scripts (`format`, `check:python`, `check:ts`, `check`, `dev`), Prettier code formatting, `"private": true` safety, and strict TypeScript (`"strict": true`).
- **7. Verified OpenRouter Free-Model Connectivity**
  - **Learning covered:** Connecting `langchain-openai` (`ChatOpenAI`) to OpenRouter (`openrouter/free`), verifying `.env` loading with `python-dotenv`, and designing for free-tier rate limits (`20 req/min`, `50 req/day`) using offline stub models for tests.

---

### Phase 1 — Pilot Backend, Seeded Database & First Claim Agent *(In Progress)*

- **8. Created `backend/` Package Structure (`backend/__init__.py`, `backend/tests/__init__.py`)**
  - **Learning covered:** Organizing Python modules as importable packages (`uv run -m ...`) and isolating test suites cleanly from production modules.
- **9. Built Database Schema & Engine (`backend/database.py` -> `backend/fastclaims.db`)**
  - **Learning covered:** Defining database-agnostic tables with **SQLAlchemy Core** (`MetaData`, `Table`, `Column`, `ForeignKey`, `JSON`), using `connect_args={"check_same_thread": False}` so SQLite works safely with FastAPI worker threads, and auto-fixing import order/whitespace with `ruff check --fix` and `ruff format`.
- **10. Built Idempotent Database Seeder (`backend/seed.py`)**
  - **Learning covered:** Reading UTF-8 JSON datasets via `pathlib.Path`, inserting parent tables (`handlers`, `policies`, `customers`) before foreign-key child tables (`claims`) inside atomic `with engine.begin():` transactions, mapping `"open"` -> `"waiting"`, and catching real type mismatches (`list[dict]` vs `dict[str, Any]` on `company.json`) with `pyright`.

---

## Active Review Notes (Before Moving to Step 1.3)

- [ ] **Fix `handlers` table columns in `backend/database.py`:** Update `handlers` to match `data/handlers.json` (`handler_id` `String` PK, `name`, `role`, `email`, `can_approve_over_limit` `Boolean`) instead of `id`/`description`/`config`, then re-run `uv run -m backend.seed`.
- [ ] **Fix `payments` nullability in `backend/database.py`:** Set `signed_off_by` and `signed_off_at` to `nullable=True` so claims `<= $1,000` can be paid directly by the agent without a handler sign-off.
- [ ] *(Recommended)* Add `ForeignKey("claims.claim_id")` on `decisions.claim_id` and `payments.claim_id`, and rename `agent_steps.details` -> `detail` (or keep it consistent with `backend/models.py` in Step 1.3).

---

## Next Up

- **Step 1.3 (`backend/models.py`):** Define Pydantic request/response schemas and `@model_validator` domain rules.
- **Step 1.4 (`backend/main.py`):** Build the 11 FastAPI endpoints with `operation_id`s and the server-side `403` over-limit (`>$1,000`) payment guardrail.
- **Step 1.5 (`backend/tests/`):** Write offline `TestClient` tests with an isolated temp SQLite database.
