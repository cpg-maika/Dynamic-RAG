# Dynamic RAG

Upload files, ask questions, get answers with citations. Built in phases to learn how RAG
(retrieval-augmented generation) works.

**Stack:** FastAPI · PostgreSQL + pgvector · React + TypeScript · Tailwind CSS

**Status:** Phase 0 (foundation) is built. Next is Phase 1: upload and parsing.

## Setup

You need Python 3.11+, Node 24+, and PostgreSQL with pgvector from **one** of the options below.
Commands are PowerShell and start from the project root.

### 1. Create `.env`

Copy the lines from `.env.example` into `.env` and choose a password.

### 2. Start a database

**Option A: PostgreSQL already installed on this machine.** Set `POSTGRES_PORT=5432` in `.env`.
Then open `psql` as the `postgres` admin user:

```powershell
& "C:\Program Files\PostgreSQL\17\bin\psql.exe" -U postgres
```

Run these once. `\password` asks for the password you put in `.env`:

```sql
CREATE ROLE dynamic_rag LOGIN;
\password dynamic_rag
CREATE DATABASE dynamic_rag OWNER dynamic_rag;
\connect dynamic_rag
CREATE EXTENSION vector;
```

The last line needs an admin, which is why the app's own user cannot do it.

**Option B: Docker Desktop.** Keep `POSTGRES_PORT=5433`, then:

```powershell
docker compose up -d
```

### 3. Backend

```powershell
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\alembic upgrade head
.venv\Scripts\uvicorn app.main:app --reload
```

### 4. Frontend (second terminal)

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. All three rows on the Status page should be green.
The API's own documentation is at http://localhost:8000/docs.

## Finding your way around

A request always travels the same path: `api/routes` → `services` → database.

| Folder | What is in it |
|---|---|
| `backend/app/core` | Settings and the database connection |
| `backend/app/api/routes` | URLs. Thin: they call a service and return its result |
| `backend/app/services` | The logic behind each URL |
| `backend/app/models` | Database tables |
| `backend/app/schemas` | Shapes of requests and responses |
| `backend/alembic/versions` | Database changes, in order |
| `frontend/src/features` | One folder per page |
| `frontend/src/api` | All calls to the backend |
| `docs/learning` | One concept note per phase |

## Checks

```powershell
cd backend
.venv\Scripts\python -m pytest
.venv\Scripts\python -m ruff check .
```

```powershell
cd frontend
npm run lint
npm run build
```

After changing a model, create a migration with
`.venv\Scripts\alembic revision --autogenerate --rev-id 0002 -m "what changed"`, using the next free
number, and read it before applying it.
