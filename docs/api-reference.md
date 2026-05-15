# API Reference

Base URL:

```text
http://localhost:5000
```

## GET /health

Returns backend health and vector index stats.

Response:

```json
{
  "ok": true,
  "index": {
    "documents": 1,
    "chunks": 42
  }
}
```

## GET /documents

Returns indexed document metadata.

Response:

```json
{
  "documents": [
    {
      "id": "file-id",
      "filename": "paper.pdf",
      "chunkCount": 42,
      "characters": 38706,
      "uploadedAt": "2026-05-15T..."
    }
  ],
  "index": {
    "documents": 1,
    "chunks": 42
  }
}
```

## GET /agent/modes

Returns supported agent modes.

Response:

```json
{
  "modes": [
    {
      "id": "answer",
      "label": "Answer Question"
    },
    {
      "id": "summarize",
      "label": "Summarize Paper"
    }
  ]
}
```

## POST /upload

Uploads and indexes a PDF.

Request:

```text
Content-Type: multipart/form-data
Field name: pdf
```

Response:

```json
{
  "document": {
    "id": "uploaded-file-id",
    "filename": "paper.pdf",
    "chunkCount": 42,
    "characters": 38706,
    "uploadedAt": "2026-05-15T..."
  },
  "extractedText": "first 2000 characters..."
}
```

Errors:

```json
{
  "error": "PDF file is required"
}
```

```json
{
  "error": "Could not process PDF"
}
```

## POST /agent/research

Runs the agentic research workflow.

Request:

```json
{
  "message": "Summarize the paper and identify the main findings",
  "mode": "summarize"
}
```

Supported modes:

- `answer`
- `summarize`
- `methodology`
- `gaps`
- `literature`

Response:

```json
{
  "mode": {
    "id": "summarize",
    "label": "Summarize Paper"
  },
  "plan": [
    {
      "name": "Identify the paper focus",
      "query": "title abstract introduction research objective",
      "purpose": "Extract the topic, problem, and research objective.",
      "sourceCount": 4
    }
  ],
  "answer": "The paper investigates...",
  "sources": [
    {
      "id": "document-id-1",
      "label": "S1.1",
      "step": "Identify the paper focus",
      "filename": "paper.pdf",
      "chunkIndex": 1,
      "score": 0.82,
      "excerpt": "source excerpt..."
    }
  ]
}
```

Errors:

```json
{
  "error": "Message is required"
}
```

```json
{
  "error": "Upload and index a PDF before running the research agent"
}
```

```json
{
  "error": "Agent research failed"
}
```

## POST /chat

Legacy direct RAG chat endpoint. The frontend now uses `/agent/research`.

Request:

```json
{
  "message": "What is the methodology?"
}
```

Response:

```json
{
  "reply": "Answer text",
  "sources": [
    {
      "label": "Source 1",
      "filename": "paper.pdf",
      "chunkIndex": 4,
      "score": 0.76,
      "excerpt": "source excerpt"
    }
  ]
}
```
