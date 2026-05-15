# AI Research Assistant

AI Research Assistant is a local agentic RAG application for analyzing research
PDFs. Users upload a paper, the backend indexes it with Gemini embeddings, and
the frontend lets users run research workflows such as summarization,
methodology extraction, research-gap analysis, and literature-review note
generation.

## What It Does

- Uploads research PDFs.
- Extracts text from PDFs.
- Splits papers into overlapping chunks.
- Generates Gemini embeddings.
- Stores chunks in an in-memory vector index.
- Runs multi-step agent workflows.
- Retrieves evidence for each agent step.
- Generates source-grounded answers.
- Shows agent plan and source snippets in the UI.

## What Is Agentic About It

The app is agentic because it does more than a single retrieve-and-answer call.
For each task, it:

1. Selects a research mode.
2. Creates a multi-step plan.
3. Runs retrieval as a tool for each step.
4. Collects evidence from multiple chunks.
5. Synthesizes a final answer from the evidence.
6. Returns an execution trace through the visible `Agent Plan`.

This is a scoped research agent, designed specifically for paper analysis.

## Tech Stack

Frontend:

- React
- Vite
- Axios

Backend:

- Node.js
- Express
- Multer
- pdf-parse
- Gemini API

## Quick Start

Backend:

```bash
cd backend
npm install
npm start
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://127.0.0.1:5173/
```

## Environment

Create `backend/.env`:

```text
GEMINI_API_KEY=your_key_here
```

Optional:

```text
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
```

## Documentation

- [Project Overview](./docs/project-overview.md)
- [System Design](./docs/system-design.md)
- [Agentic Workflow](./docs/agentic-workflow.md)
- [API Reference](./docs/api-reference.md)
- [Runbook](./docs/runbook.md)

## Status

This is a completed functional prototype. It is ready for local use,
demonstration, and project submission.

Production upgrades would include persistent vector storage, user/session
management, page-level citations, background indexing jobs, and deployment
configuration.
