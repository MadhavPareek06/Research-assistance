# System Design

## High-Level Architecture

```mermaid
flowchart LR
  User[User] --> UI[React Frontend]
  UI -->|Upload PDF| API[Express Backend]
  UI -->|Run Agent Task| API

  API --> PDF[PDF Service]
  API --> EMB[Embedding Service]
  API --> VEC[In-Memory Vector Index]
  API --> AGENT[Agent Service]
  API --> GEMINI[Gemini API]

  PDF -->|Extracted text| API
  EMB -->|Chunk embeddings| GEMINI
  AGENT -->|Step queries| VEC
  AGENT -->|Synthesis prompt| GEMINI
  VEC -->|Relevant chunks| AGENT
  GEMINI -->|Final answer| API
  API -->|Answer, plan, sources| UI
```

## Runtime Components

### Frontend

Path: `frontend/`

Technology:

- React
- Vite
- Axios

Responsibilities:

- Upload PDFs.
- Show indexed document stats.
- Let users choose an agent mode.
- Send research tasks to the backend.
- Display answer, agent plan, and source snippets.

### Backend

Path: `backend/`

Technology:

- Node.js
- Express
- Multer
- Gemini SDK
- pdf-parse

Responsibilities:

- Accept PDF uploads.
- Extract PDF text.
- Chunk and embed document text.
- Store vectors in memory.
- Run agent workflows.
- Call Gemini for embeddings and answer synthesis.

## Backend Services

```mermaid
flowchart TD
  Server[server.js] --> PdfService[pdfService.js]
  Server --> EmbeddingService[embeddingService.js]
  Server --> VectorService[vectorService.js]
  Server --> AgentService[agentService.js]

  PdfService --> Extract[Extract text from uploaded PDF]
  EmbeddingService --> Embed[Create Gemini embeddings]
  VectorService --> Chunk[Chunk text]
  VectorService --> Search[Similarity + keyword retrieval]
  AgentService --> Plan[Create research plan]
  AgentService --> Tools[Call retrieval tool per step]
  AgentService --> Synthesize[Ask Gemini to synthesize answer]
```

## PDF Upload And Indexing Flow

```mermaid
sequenceDiagram
  participant U as User
  participant F as Frontend
  participant B as Backend
  participant P as PDF Service
  participant E as Embedding Service
  participant G as Gemini API
  participant V as Vector Index

  U->>F: Select PDF and upload
  F->>B: POST /upload
  B->>P: extractTextFromPDF(file)
  P-->>B: Extracted text
  B->>V: chunkText(text)
  loop For each chunk
    B->>E: embedText(chunk)
    E->>G: embedContent
    G-->>E: Embedding vector
    E-->>B: Vector
  end
  B->>V: addDocumentToIndex(document, chunks)
  V-->>B: Document metadata
  B-->>F: Indexed document result
  F-->>U: Show document/chunk count
```

## Agent Research Flow

```mermaid
sequenceDiagram
  participant U as User
  participant F as Frontend
  participant B as Backend
  participant A as Agent Service
  participant V as Vector Index
  participant G as Gemini API

  U->>F: Enter task and choose mode
  F->>B: POST /agent/research
  B->>A: runResearchAgent(goal, mode)
  A->>A: Select mode-specific plan
  loop For each planned step
    A->>V: searchIndex(step query)
    V-->>A: Relevant chunks
  end
  A->>G: Synthesis prompt with plan + evidence
  G-->>A: Final answer
  A-->>B: Mode, plan, answer, sources
  B-->>F: Agent result
  F-->>U: Show answer, plan, and source excerpts
```

## Data Model

### Document Metadata

```json
{
  "id": "uploaded-file-id",
  "filename": "paper.pdf",
  "chunkCount": 42,
  "characters": 38706,
  "uploadedAt": "2026-05-15T..."
}
```

### Chunk Record

```json
{
  "id": "document-id-1",
  "documentId": "document-id",
  "filename": "paper.pdf",
  "chunkIndex": 1,
  "content": "chunk text",
  "embedding": [0.01, 0.02]
}
```

### Agent Result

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
  "answer": "Final source-grounded answer",
  "sources": [
    {
      "label": "S1.1",
      "step": "Identify the paper focus",
      "filename": "paper.pdf",
      "chunkIndex": 1,
      "score": 0.82,
      "excerpt": "source snippet"
    }
  ]
}
```

## Deployment Shape

```mermaid
flowchart TB
  subgraph Local Machine
    Browser[Browser]
    Frontend[Vite Dev Server :5173]
    Backend[Express API :5000]
    Uploads[backend/uploads]
    Memory[(In-Memory Vector Index)]
  end

  subgraph External
    Gemini[Google Gemini API]
  end

  Browser --> Frontend
  Frontend --> Backend
  Backend --> Uploads
  Backend --> Memory
  Backend --> Gemini
```

## Production Upgrade Design

For production, replace the in-memory index with a persistent vector database.

```mermaid
flowchart LR
  Backend[Express Backend] --> Queue[Job Queue]
  Queue --> Worker[Indexing Worker]
  Worker --> VectorDB[(ChromaDB or other Vector DB)]
  Worker --> ObjectStore[(PDF Storage)]
  Backend --> SQL[(App Database)]
  Backend --> VectorDB
  Backend --> Gemini[Gemini API]
```
