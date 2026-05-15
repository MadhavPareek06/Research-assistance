import { useEffect, useMemo, useState } from "react";
import axios from "axios";
import "./App.css";

const API_URL = "http://localhost:5000";
const AGENT_MODES = [
  { id: "answer", label: "Answer" },
  { id: "summarize", label: "Summarize" },
  { id: "methodology", label: "Methods" },
  { id: "gaps", label: "Gaps" },
  { id: "literature", label: "Review Notes" },
];

function App() {
  const [message, setMessage] = useState("");
  const [agentMode, setAgentMode] = useState("answer");
  const [file, setFile] = useState(null);
  const [documents, setDocuments] = useState([]);
  const [indexStats, setIndexStats] = useState({ documents: 0, chunks: 0 });
  const [chatHistory, setChatHistory] = useState([]);
  const [uploadStatus, setUploadStatus] = useState("");
  const [error, setError] = useState("");
  const [isUploading, setIsUploading] = useState(false);
  const [isAsking, setIsAsking] = useState(false);

  const hasDocuments = documents.length > 0;
  const canAsk = message.trim() && !isAsking;
  const canUpload = file && !isUploading;

  const latestDocument = useMemo(() => documents[documents.length - 1], [documents]);

  useEffect(() => {
    let isMounted = true;

    const loadInitialDocuments = async () => {
      try {
        const res = await axios.get(`${API_URL}/documents`);

        if (isMounted) {
          setDocuments(res.data.documents);
          setIndexStats(res.data.index);
        }
      } catch {
        if (isMounted) {
          setError("Backend is not reachable. Start the backend on port 5000.");
        }
      }
    };

    loadInitialDocuments();

    return () => {
      isMounted = false;
    };
  }, []);

  const uploadPdf = async (event) => {
    event.preventDefault();

    if (!file) {
      return;
    }

    setIsUploading(true);
    setError("");
    setUploadStatus("Indexing PDF...");

    try {
      const formData = new FormData();
      formData.append("pdf", file);

      const res = await axios.post(`${API_URL}/upload`, formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });

      setDocuments((current) => [...current, res.data.document]);
      setIndexStats((current) => ({
        documents: current.documents + 1,
        chunks: current.chunks + res.data.document.chunkCount,
      }));
      setUploadStatus(`${res.data.document.filename} indexed`);
      setFile(null);
      event.target.reset();
    } catch (err) {
      setError(err.response?.data?.error || "Upload failed");
      setUploadStatus("");
    } finally {
      setIsUploading(false);
    }
  };

  const sendMessage = async (event) => {
    event.preventDefault();

    const question = message.trim();

    if (!question) {
      return;
    }

    setIsAsking(true);
    setError("");
    setMessage("");

    try {
      const res = await axios.post(`${API_URL}/agent/research`, {
        message: question,
        mode: agentMode,
      });

      setChatHistory((current) => [
        ...current,
        {
          question,
          mode: res.data.mode,
          answer: res.data.answer,
          plan: res.data.plan || [],
          sources: res.data.sources || [],
        },
      ]);
    } catch (err) {
      setError(err.response?.data?.error || "Chat failed");
      setMessage(question);
    } finally {
      setIsAsking(false);
    }
  };

  return (
    <main className="app-shell">
      <section className="workspace">
        <aside className="library-panel" aria-label="Research library">
          <div>
            <p className="eyebrow">Research Library</p>
            <h1>AI Research Assistant</h1>
          </div>

          <form className="upload-box" onSubmit={uploadPdf}>
            <label htmlFor="pdf-upload">PDF paper</label>
            <input
              id="pdf-upload"
              type="file"
              accept="application/pdf"
              onChange={(event) => setFile(event.target.files[0] || null)}
            />
            <button type="submit" disabled={!canUpload}>
              {isUploading ? "Indexing" : "Upload"}
            </button>
          </form>

          {uploadStatus && <p className="status-text">{uploadStatus}</p>}
          {error && <p className="error-text">{error}</p>}

          <div className="stats-grid" aria-label="Index stats">
            <div>
              <span>{indexStats.documents}</span>
              <p>Documents</p>
            </div>
            <div>
              <span>{indexStats.chunks}</span>
              <p>Chunks</p>
            </div>
          </div>

          <div className="document-list">
            <div className="panel-heading">
              <h2>Indexed Papers</h2>
              {latestDocument && <span>Latest: {latestDocument.chunkCount} chunks</span>}
            </div>

            {hasDocuments ? (
              documents.map((doc) => (
                <article className="document-row" key={doc.id}>
                  <strong>{doc.filename}</strong>
                  <span>{doc.characters.toLocaleString()} characters</span>
                </article>
              ))
            ) : (
              <p className="empty-state">Upload a PDF to ground answers in its text.</p>
            )}
          </div>
        </aside>

        <section className="chat-panel" aria-label="Research chat">
          <div className="chat-feed">
            {chatHistory.length ? (
              chatHistory.map((item, index) => (
                <article className="chat-turn" key={`${item.question}-${index}`}>
                  <div className="question">
                    <span>{item.mode?.label || "Agent"} Request</span>
                    <p>{item.question}</p>
                  </div>

                  {item.plan?.length > 0 && (
                    <div className="agent-plan">
                      <span>Agent Plan</span>
                      {item.plan.map((step, stepIndex) => (
                        <article key={`${step.name}-${stepIndex}`}>
                          <strong>{stepIndex + 1}. {step.name}</strong>
                          <p>{step.purpose}</p>
                          <small>{step.sourceCount} sources inspected</small>
                        </article>
                      ))}
                    </div>
                  )}

                  <div className="answer">
                    <span>Answer</span>
                    <p>{item.answer}</p>
                  </div>

                  {item.sources.length > 0 && (
                    <div className="source-list">
                      {item.sources.map((source) => (
                        <details key={source.id}>
                          <summary>
                            {source.label} - {source.filename} - score {source.score}
                          </summary>
                          <p>{source.excerpt}</p>
                        </details>
                      ))}
                    </div>
                  )}
                </article>
              ))
            ) : (
              <div className="welcome-panel">
                <h2>Give the research agent a task.</h2>
                <p>
                  It plans a small workflow, searches the indexed PDFs as a tool, and synthesizes
                  an evidence-grounded answer with an execution trace.
                </p>
              </div>
            )}
          </div>

          <form className="chat-form" onSubmit={sendMessage}>
            <div className="composer">
              <div className="mode-tabs" aria-label="Agent mode">
                {AGENT_MODES.map((mode) => (
                  <button
                    className={agentMode === mode.id ? "active" : ""}
                    key={mode.id}
                    type="button"
                    onClick={() => setAgentMode(mode.id)}
                  >
                    {mode.label}
                  </button>
                ))}
              </div>
              <textarea
                rows="4"
                value={message}
                placeholder={hasDocuments ? "Ask the agent to analyze the paper..." : "Upload a PDF, then give the agent a task..."}
                onChange={(event) => setMessage(event.target.value)}
              />
            </div>
            <button type="submit" disabled={!canAsk}>
              {isAsking ? "Running" : "Run Agent"}
            </button>
          </form>
        </section>
      </section>
    </main>
  );
}

export default App;
