const EMBEDDING_MODEL = process.env.GEMINI_EMBEDDING_MODEL || "gemini-embedding-001";

export const createEmbeddingService = (genAI) => {
  const model = genAI.getGenerativeModel({
    model: EMBEDDING_MODEL,
  });

  const embedText = async (text) => {
    const input = String(text || "").trim();

    if (!input) {
      throw new Error("Cannot embed empty text");
    }

    const result = await model.embedContent(input);
    return result.embedding.values;
  };

  return {
    embedText,
  };
};
