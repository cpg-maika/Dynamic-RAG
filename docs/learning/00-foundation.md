# Phase 0: Foundation

## The problem RAG solves

An LLM only knows what it was trained on. It has never seen your files, and there are far too many
of them to paste into every question. RAG (retrieval-augmented generation) fixes this in two steps:

1. **Retrieve** the few passages that matter for this question.
2. **Generate** an answer from those passages only.

The LLM can only be as good as what we retrieve. If the right passage is not found, no model can
answer correctly. That is why most phases of this project are about retrieval.

## Two flows, one database

- **Ingestion** is slow and happens once per file: parse, chunk, embed, store.
- **Query** must be fast and happens on every question: search, rank, answer.

They meet only in PostgreSQL. Because they are separate, nobody has to wait for 5,000 uploads to
finish before asking a question. On one laptop they still share the same CPU, so heavy ingestion can
make answers slower. On a server, ingestion can move to its own machine.

## What we built, and why

**PostgreSQL with pgvector.** pgvector adds a `vector` column type and a way to find the nearest
vectors. File records, text, vectors and the keyword index can all live in one database, so
deleting a file can remove everything about it in one transaction.

**Migrations (Alembic).** Each database change is a numbered file. Anyone can go from an empty
database to the current one with a single command. See
`backend/alembic/versions/0001_vector_and_collections.py`.

**Layers.** `routes` handle HTTP, `services` hold the logic. The upload worker in Phase 1 can then
use the same services without going through a URL.

**A health check that explains itself.** The API starts even when the database is down and tells
you what to fix. See `backend/app/services/health.py`.

## Try it

1. Open the Status page with everything running: three green rows.
2. Stop the API and wait 5 seconds. What does the page say about PostgreSQL, and why is that
   "Unknown" and not "Not connected"?
3. Open http://localhost:8000/docs and call `/api/health` yourself.

<details>
<summary>Answer to 2</summary>

The browser never talks to PostgreSQL. It only knows what the API tells it, so when the API is gone
the state of the database really is unknown.
</details>

## Next: Phase 1

Turning PDFs, Word files, spreadsheets, slides and scans into clean text, while remembering which
page each piece came from. Without that, exact citations in Phase 7 would be impossible.
