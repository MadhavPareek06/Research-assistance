const RESEARCH_MODES = {
  answer: {
    label: "Answer Question",
    steps: (goal) => [
      {
        name: "Clarify the research question",
        query: goal,
        purpose: "Find the most directly relevant evidence for the user's question.",
      },
      {
        name: "Check supporting context",
        query: `${goal} methodology results conclusion limitations`,
        purpose: "Look for nearby context that supports or qualifies the answer.",
      },
    ],
  },
  summarize: {
    label: "Summarize Paper",
    steps: (goal) => [
      {
        name: "Identify the paper focus",
        query: `${goal} title abstract introduction research objective`,
        purpose: "Extract the topic, problem, and research objective.",
      },
      {
        name: "Extract method and setup",
        query: `${goal} methodology experiment materials procedure analysis`,
        purpose: "Find how the study was performed.",
      },
      {
        name: "Extract results and conclusion",
        query: `${goal} results discussion conclusion findings`,
        purpose: "Find the main findings and conclusion.",
      },
    ],
  },
  methodology: {
    label: "Extract Methodology",
    steps: (goal) => [
      {
        name: "Find experimental design",
        query: `${goal} methodology experimental design procedure`,
        purpose: "Identify the core research design.",
      },
      {
        name: "Find materials and measurements",
        query: `${goal} materials samples measurements instruments parameters`,
        purpose: "Identify materials, variables, instruments, and metrics.",
      },
      {
        name: "Find analysis workflow",
        query: `${goal} analysis calculation characterization evaluation`,
        purpose: "Identify how observations were analyzed.",
      },
    ],
  },
  gaps: {
    label: "Find Research Gaps",
    steps: (goal) => [
      {
        name: "Find stated limitations",
        query: `${goal} limitation limitations future work challenge`,
        purpose: "Look for limitations or future-work statements.",
      },
      {
        name: "Find scope boundaries",
        query: `${goal} scope conditions assumptions samples temperature pressure`,
        purpose: "Identify what conditions, materials, or cases were not covered.",
      },
      {
        name: "Find open questions",
        query: `${goal} contradiction unclear mechanism further investigation`,
        purpose: "Infer grounded research gaps from the evidence.",
      },
    ],
  },
  literature: {
    label: "Literature Review Notes",
    steps: (goal) => [
      {
        name: "Extract contribution",
        query: `${goal} contribution novelty objective abstract`,
        purpose: "Identify what this paper contributes.",
      },
      {
        name: "Extract prior work",
        query: `${goal} previous studies literature reported researchers references`,
        purpose: "Find how the paper positions itself against prior work.",
      },
      {
        name: "Extract reusable notes",
        query: `${goal} findings conclusion implication significance`,
        purpose: "Create notes useful for a literature review.",
      },
    ],
  },
};

const getMode = (mode) => RESEARCH_MODES[mode] || RESEARCH_MODES.answer;

const formatEvidence = (step, stepIndex) => {
  if (!step.sources.length) {
    return `[Step ${stepIndex + 1}] ${step.name}
No matching evidence was retrieved.`;
  }

  const sources = step.sources
    .map((source, sourceIndex) => {
      return `[S${stepIndex + 1}.${sourceIndex + 1}] ${source.filename}, chunk ${source.chunkIndex}, relevance ${source.score.toFixed(3)}
${source.content}`;
    })
    .join("\n\n");

  return `[Step ${stepIndex + 1}] ${step.name}
Purpose: ${step.purpose}
${sources}`;
};

const buildSynthesisPrompt = ({ goal, mode, plan, evidence }) => {
  const modeConfig = getMode(mode);

  return `You are an agentic AI research assistant. You planned a multi-step research workflow, used retrieval as a tool, and now must synthesize the final answer.

Mode: ${modeConfig.label}
User goal: ${goal}

Rules:
- Answer only from the retrieved evidence.
- Cite claims with source ids like [S1.1] or [S2.3].
- If evidence is weak or missing, say that directly.
- Include a short "Agent trace" section that explains the steps you performed.
- Keep the answer useful for a researcher.

Plan:
${plan.map((step, index) => `${index + 1}. ${step.name}: ${step.purpose}`).join("\n")}

Evidence:
${evidence.map(formatEvidence).join("\n\n")}`;
};

export const getResearchModes = () => Object.entries(RESEARCH_MODES).map(([id, config]) => ({
  id,
  label: config.label,
}));

export const runResearchAgent = async ({ goal, mode, searchIndex, embedText, model }) => {
  const modeConfig = getMode(mode);
  const plan = modeConfig.steps(goal);
  const evidence = [];

  for (const step of plan) {
    const sources = await searchIndex(step.query, embedText, 4);

    evidence.push({
      ...step,
      sources,
    });
  }

  const prompt = buildSynthesisPrompt({
    goal,
    mode,
    plan,
    evidence,
  });
  const result = await model.generateContent(prompt);

  return {
    mode: {
      id: RESEARCH_MODES[mode] ? mode : "answer",
      label: modeConfig.label,
    },
    plan: evidence.map((step) => ({
      name: step.name,
      query: step.query,
      purpose: step.purpose,
      sourceCount: step.sources.length,
    })),
    answer: result.response.text(),
    sources: evidence.flatMap((step, stepIndex) =>
      step.sources.map((source, sourceIndex) => ({
        id: source.id,
        label: `S${stepIndex + 1}.${sourceIndex + 1}`,
        step: step.name,
        filename: source.filename,
        chunkIndex: source.chunkIndex,
        score: Number(source.score.toFixed(3)),
        excerpt: source.content.slice(0, 420),
      })),
    ),
  };
};
