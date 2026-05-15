import express from "express";
import cors from "cors";
import dotenv from "dotenv";
import { GoogleGenerativeAI } from "@google/generative-ai";
import multer from "multer";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { extractTextFromPDF } from "./services/pdfService.js";
import { createEmbeddingService } from "./services/embeddingService.js";
import { getResearchModes, runResearchAgent } from "./services/agentService.js";
import { addDocumentToIndex, getIndexedDocuments, getIndexStats, searchIndex } from "./services/vectorService.js";


dotenv.config();

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const uploadsDir = path.join(__dirname, "uploads");

fs.mkdirSync(uploadsDir, { recursive: true });

const app = express();
const upload = multer({
  dest: uploadsDir,
  fileFilter: (_req, file, cb) => {
    if (file.mimetype === "application/pdf") {
      cb(null, true);
      return;
    }

    cb(new Error("Only PDF files are supported"));
  },
  limits: {
    fileSize: 15 * 1024 * 1024,
  },
});

app.use(cors());
app.use(express.json());

const genAI = new GoogleGenerativeAI(process.env.GEMINI_API_KEY);
const embeddingService = createEmbeddingService(genAI);

const buildResearchPrompt = (message, matches) => {
  if (!matches.length) {
    return `You are an AI research assistant. The user has not uploaded any indexed research papers yet.

User question:
${message}

Give a concise answer and tell the user to upload a PDF when document-specific evidence is needed.`;
  }

  const context = matches
    .map((match, index) => {
      return `[Source ${index + 1}] ${match.filename}, chunk ${match.chunkIndex}, relevance ${match.score.toFixed(3)}
${match.content}`;
    })
    .join("\n\n");

  return `You are an AI research assistant answering from uploaded research papers.

Rules:
- Use the provided sources first.
- If the sources do not contain enough evidence, say what is missing.
- Cite sources inline as [Source 1], [Source 2], etc.
- Keep the answer clear, technical, and concise.

User question:
${message}

Sources:
${context}`;
};

app.get("/health", (_req, res) => {
  res.json({
    ok: true,
    index: getIndexStats(),
  });
});

app.get("/documents", (_req, res) => {
  res.json({
    documents: getIndexedDocuments(),
    index: getIndexStats(),
  });
});

app.get("/agent/modes", (_req, res) => {
  res.json({
    modes: getResearchModes(),
  });
});

app.post("/chat", async (req, res) => {
  try {
    const { message } = req.body;

    if (!message || !message.trim()) {
      res.status(400).json({
        error: "Message is required",
      });
      return;
    }

    const matches = await searchIndex(message, embeddingService.embedText, 5);
    const prompt = buildResearchPrompt(message, matches);

    const model = genAI.getGenerativeModel({
      model: "gemini-2.5-flash",
    });

    const result = await model.generateContent(prompt);

    res.json({
      reply: result.response.text(),
      sources: matches.map((match, index) => ({
        id: match.id,
        label: `Source ${index + 1}`,
        filename: match.filename,
        chunkIndex: match.chunkIndex,
        score: Number(match.score.toFixed(3)),
        excerpt: match.content.slice(0, 420),
      })),
    });

  } catch (error) {
    console.log(error);
    res.status(500).json({
      error: "Something went wrong",
    });
  }
});

app.post("/agent/research", async (req, res) => {
  try {
    const { message, mode = "answer" } = req.body;

    if (!message || !message.trim()) {
      res.status(400).json({
        error: "Message is required",
      });
      return;
    }

    if (!getIndexStats().chunks) {
      res.status(400).json({
        error: "Upload and index a PDF before running the research agent",
      });
      return;
    }

    const model = genAI.getGenerativeModel({
      model: "gemini-2.5-flash",
    });

    const research = await runResearchAgent({
      goal: message,
      mode,
      searchIndex,
      embedText: embeddingService.embedText,
      model,
    });

    res.json(research);
  } catch (error) {
    console.log(error);
    res.status(500).json({
      error: "Agent research failed",
    });
  }
});

app.post("/upload", upload.single("pdf"), async (req, res) => {
  try {
    if (!req.file) {
      res.status(400).json({
        error: "PDF file is required",
      });
      return;
    }

    const text = await extractTextFromPDF(req.file.path);
    const documentId = req.file.filename;
    const indexed = await addDocumentToIndex({
      documentId,
      filename: req.file.originalname,
      text,
    }, embeddingService.embedText);

    res.json({
      document: indexed.document,
      extractedText: text.slice(0, 2000),
    });

  } catch (error) {
    console.log(error);
    res.status(500).json({
      error: "Could not process PDF",
    });
  }
});

app.listen(5000, () => {
  console.log("Server running");
});
