# Agentic Workflow

## What Is Agentic About This Project

The project is agentic because the backend no longer performs only one direct
retrieval and one answer generation. It now runs a small research workflow:

1. The user gives a research goal.
2. The user chooses an agent mode.
3. The agent selects a mode-specific plan.
4. Each plan contains multiple research steps.
5. Each step uses retrieval as a tool.
6. The agent collects evidence across steps.
7. The agent synthesizes a final answer.
8. The response includes an execution trace and source labels.

This is a lightweight agent, not a fully autonomous general-purpose agent. It is
purpose-built for research-paper analysis.

## RAG vs Agentic RAG

### Basic RAG

```mermaid
flowchart LR
  Q[User Question] --> R[Retrieve Chunks]
  R --> LLM[LLM Answer]
  LLM --> A[Answer]
```

Basic RAG does one retrieval pass and one answer pass.

### This Project: Agentic RAG

```mermaid
flowchart TD
  Goal[User Goal] --> Mode[Select Agent Mode]
  Mode --> Plan[Create Multi-Step Plan]
  Plan --> Step1[Step 1 Retrieval]
  Plan --> Step2[Step 2 Retrieval]
  Plan --> Step3[Step 3 Retrieval]
  Step1 --> Evidence[Evidence Bundle]
  Step2 --> Evidence
  Step3 --> Evidence
  Evidence --> Synthesis[LLM Synthesis]
  Synthesis --> Trace[Answer + Agent Trace + Sources]
```

Agentic RAG uses planning plus repeated tool calls before the final answer.

## Agent Modes

### Answer

Purpose: answer a direct research question.

Steps:

- Clarify the research question.
- Check supporting context.

### Summarize

Purpose: produce a structured paper summary.

Steps:

- Identify the paper focus.
- Extract method and setup.
- Extract results and conclusion.

### Methods

Purpose: inspect methodology.

Steps:

- Find experimental design.
- Find materials and measurements.
- Find analysis workflow.

### Gaps

Purpose: identify research gaps.

Steps:

- Find stated limitations.
- Find scope boundaries.
- Find open questions.

### Review Notes

Purpose: produce notes for a literature review.

Steps:

- Extract contribution.
- Extract prior work.
- Extract reusable notes.

## Agent Tool Use

The agent currently has one tool: document retrieval.

Tool:

```text
searchIndex(query, embedText, limit)
```

Inputs:

- Step query
- Gemini embedding function
- Result limit

Outputs:

- Matching chunks
- Similarity score
- Filename
- Chunk index
- Excerpt

The agent uses this tool multiple times per request, once for each planned
research step.

## Agent Execution Trace

Each agent response includes a plan:

```json
[
  {
    "name": "Extract method and setup",
    "query": "methodology experiment materials procedure analysis",
    "purpose": "Find how the study was performed.",
    "sourceCount": 4
  }
]
```

The frontend displays this plan under `Agent Plan`, so the user can see what the
agent did before producing the answer.

## Source Labels

Sources use step-aware labels:

```text
S1.1 = Step 1, source 1
S2.3 = Step 2, source 3
S3.2 = Step 3, source 2
```

This is more transparent than generic source numbering because it shows which
agent step found the evidence.

## Agent Decision Boundary

The current agent does not freely invent arbitrary tools. Its autonomy is scoped:

- It chooses a mode-specific plan.
- It runs multiple retrieval actions.
- It synthesizes across evidence.
- It reports its trace.

It does not yet:

- Browse the web.
- Persist long-term memory.
- Create tasks in the background.
- Dynamically write new tools.
- Decide an unlimited number of steps.

This is intentional for a controlled research assistant prototype.

## Future Agentic Upgrades

The next agent upgrades would be:

- Dynamic planner: Gemini generates the plan instead of fixed mode templates.
- Tool router: choose between PDF search, web search, citation extraction, table
  extraction, and summarization.
- Reflection pass: verify whether retrieved evidence is enough.
- Page citations: cite page numbers instead of only chunk numbers.
- Multi-document comparison: compare several papers automatically.
- Memory: remember user research goals and previous findings.
- Report writer: generate structured literature review drafts.
