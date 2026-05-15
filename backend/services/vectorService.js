const DEFAULT_CHUNK_SIZE = 1200;
const DEFAULT_CHUNK_OVERLAP = 180;

const documents = new Map();
const chunks = [];
const STOP_WORDS = new Set([
  "a",
  "an",
  "and",
  "are",
  "as",
  "at",
  "be",
  "by",
  "for",
  "from",
  "how",
  "in",
  "is",
  "it",
  "main",
  "of",
  "on",
  "or",
  "paper",
  "research",
  "study",
  "summarize",
  "the",
  "this",
  "to",
  "what",
  "with",
]);

const normalizeWhitespace = (text) => String(text || "").replace(/\s+/g, " ").trim();

export const chunkText = (text, chunkSize = DEFAULT_CHUNK_SIZE, overlap = DEFAULT_CHUNK_OVERLAP) => {
  const cleanText = normalizeWhitespace(text);
  const result = [];
  let start = 0;

  while (start < cleanText.length) {
    const targetEnd = Math.min(start + chunkSize, cleanText.length);
    let end = targetEnd;

    if (targetEnd < cleanText.length) {
      const sentenceBreak = cleanText.lastIndexOf(". ", targetEnd);
      const paragraphBreak = cleanText.lastIndexOf("\n", targetEnd);
      const bestBreak = Math.max(sentenceBreak, paragraphBreak);

      if (bestBreak > start + chunkSize * 0.55) {
        end = bestBreak + 1;
      }
    }

    const content = cleanText.slice(start, end).trim();

    if (content) {
      result.push(content);
    }

    if (end >= cleanText.length) {
      break;
    }

    start = Math.max(0, end - overlap);
  }

  return result;
};

const cosineSimilarity = (a, b) => {
  let dot = 0;
  let normA = 0;
  let normB = 0;

  for (let i = 0; i < Math.min(a.length, b.length); i += 1) {
    dot += a[i] * b[i];
    normA += a[i] * a[i];
    normB += b[i] * b[i];
  }

  if (!normA || !normB) {
    return 0;
  }

  return dot / (Math.sqrt(normA) * Math.sqrt(normB));
};

const getTerms = (text) => {
  const matches = String(text || "").toLowerCase().match(/[a-z][a-z0-9-]{2,}/g) || [];
  return new Set(matches.filter((term) => !STOP_WORDS.has(term)));
};

const keywordScore = (query, content) => {
  const queryTerms = getTerms(query);

  if (!queryTerms.size) {
    return 0;
  }

  const contentTerms = getTerms(content);
  let hits = 0;

  for (const term of queryTerms) {
    if (contentTerms.has(term)) {
      hits += 1;
    }
  }

  return hits / queryTerms.size;
};

export const addDocumentToIndex = async ({ documentId, filename, text }, embedText) => {
  const documentChunks = chunkText(text);
  const indexedChunks = [];
  const document = {
    id: documentId,
    filename,
    chunkCount: documentChunks.length,
    characters: text.length,
    uploadedAt: new Date().toISOString(),
  };

  for (let index = 0; index < documentChunks.length; index += 1) {
    const content = documentChunks[index];
    const embedding = await embedText(content);
    const chunk = {
      id: `${documentId}-${index + 1}`,
      documentId,
      filename,
      chunkIndex: index + 1,
      content,
      embedding,
    };

    indexedChunks.push(chunk);
  }

  documents.set(documentId, document);
  chunks.push(...indexedChunks);

  return {
    document,
    chunks: indexedChunks,
  };
};

export const searchIndex = async (query, embedText, limit = 5) => {
  if (!chunks.length) {
    return [];
  }

  const queryEmbedding = await embedText(query);

  return chunks
    .map((chunk) => {
      const semanticScore = cosineSimilarity(queryEmbedding, chunk.embedding);
      const lexicalScore = keywordScore(query, chunk.content);

      return {
        ...chunk,
        score: semanticScore * 0.82 + lexicalScore * 0.18,
      };
    })
    .sort((a, b) => b.score - a.score)
    .slice(0, limit);
};

export const getIndexedDocuments = () => Array.from(documents.values());

export const getIndexStats = () => ({
  documents: documents.size,
  chunks: chunks.length,
});
