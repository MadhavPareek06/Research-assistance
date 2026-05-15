# Runbook

## Requirements

- Node.js
- npm
- A Gemini API key

## Environment Variables

Create `backend/.env`:

```text
GEMINI_API_KEY=your_key_here
```

Optional:

```text
GEMINI_EMBEDDING_MODEL=gemini-embedding-001
```

The default embedding model is `gemini-embedding-001`.

## Install Dependencies

Backend:

```bash
cd backend
npm install
```

Frontend:

```bash
cd frontend
npm install
```

## Run The App

Backend:

```bash
cd backend
npm start
```

Frontend:

```bash
cd frontend
npm run dev
```

Open:

```text
http://127.0.0.1:5173/
```

## Test Commands

Backend syntax checks:

```bash
cd backend
npm test
```

Frontend lint:

```bash
cd frontend
npm run lint
```

Frontend build:

```bash
cd frontend
npm run build
```

## Demo Script

1. Start backend and frontend.
2. Open the frontend.
3. Upload a research PDF.
4. Wait until the document is indexed.
5. Choose `Summarize`.
6. Ask:

```text
Summarize this paper and identify the methodology and key findings.
```

7. Show the answer, agent plan, and sources.
8. Choose `Gaps`.
9. Ask:

```text
What research gaps or limitations can be identified from this paper?
```

## Troubleshooting

### Could not process PDF

Possible causes:

- The file is not a valid PDF.
- The PDF parser could not extract text.
- The Gemini embedding request failed.
- The API key is missing or invalid.

Check backend logs for the exact error.

### Upload works but agent says no PDF is indexed

The current vector index is in memory. If the backend restarted, upload the PDF
again.

### Gemini model 404

Use a model that supports `embedContent`. The current default is:

```text
gemini-embedding-001
```

### Frontend cannot reach backend

Confirm backend is running:

```text
http://localhost:5000/health
```

### Answers include weak sources

The retriever uses semantic similarity plus keyword overlap, but PDF extraction
can still produce noisy chunks. Production upgrades should add page metadata,
section detection, and reference-section filtering.

## Known Limitations

- In-memory vector index resets on backend restart.
- No authentication.
- No per-user document separation.
- No page-number citation support yet.
- No streaming progress for long PDF indexing.
- No persistent database.

## Suggested Production Roadmap

1. Add persistent vector storage with ChromaDB.
2. Store document metadata in SQLite/PostgreSQL.
3. Add page-aware PDF parsing.
4. Add async indexing jobs and progress status.
5. Add user accounts or session IDs.
6. Add multi-document comparison mode.
7. Add report export to Markdown or DOCX.
