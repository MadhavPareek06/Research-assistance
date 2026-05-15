# Project Overview

## What This Project Does

AI Research Assistant is a local research-paper analysis app. A user uploads a
PDF, the backend extracts and indexes the text, and the frontend lets the user
ask research questions or run guided analysis workflows.

The app is built as a document-grounded RAG and agentic research prototype:

1. Upload a research PDF.
2. Extract text from the PDF.
3. Split the text into overlapping chunks.
4. Generate Gemini embeddings for each chunk.
5. Store chunks in an in-memory vector index.
6. Let the user choose an agent mode.
7. The agent creates a multi-step research plan.
8. Each step retrieves relevant chunks.
9. Gemini synthesizes a final answer from the retrieved evidence.
10. The UI shows the answer, plan, and source snippets.

## Main User Workflows

### Upload And Index A Paper

The user uploads a PDF from the frontend. The backend validates that it is a PDF,
extracts text, chunks the text, embeds every chunk, and stores it in the vector
index.

### Ask A Research Question

The user enters a question and chooses the `Answer` mode. The backend runs a
small multi-step agent workflow that retrieves direct and supporting evidence,
then generates an answer with citations.

### Run Research Modes

The UI provides several agent modes:

- `Answer`: answer a specific question from the indexed paper.
- `Summarize`: extract focus, methodology, findings, and conclusion.
- `Methods`: inspect experimental design, materials, measurements, and analysis.
- `Gaps`: identify limitations, scope boundaries, and possible research gaps.
- `Review Notes`: produce notes useful for literature review writing.

## What Makes It Useful

- It answers from uploaded documents instead of only from model memory.
- It exposes source snippets so users can inspect evidence.
- It performs multi-step retrieval rather than one-shot chat.
- It gives an execution trace through the agent plan.
- It is lightweight enough to run locally as a student/research prototype.

## Current Completion Level

This project is complete as a working prototype.

It is ready for:

- Demonstration
- Coursework/project submission
- Local research-paper Q&A
- Explaining RAG and agentic design
- Further extension into a production system

It is not yet production hardened because:

- The vector index is in memory and resets when the backend restarts.
- There is no authentication or user/session isolation.
- Uploaded files are stored locally without cleanup policy.
- PDF page-level citations are not yet extracted.
- Long indexing jobs do not yet have progress events.
