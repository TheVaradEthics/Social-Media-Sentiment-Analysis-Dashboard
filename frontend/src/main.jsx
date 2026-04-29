import React, { useEffect, useMemo, useState } from "react";
import { createRoot } from "react-dom/client";
import {
  Activity,
  BarChart3,
  Brain,
  CheckCircle,
  Loader2,
  MessageSquareText,
  PlayCircle,
  RefreshCw,
  Server,
  Sparkles
} from "lucide-react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis
} from "recharts";
import "./style.css";

const API_BASE = "http://127.0.0.1:8000";

const COLORS = {
  positive: "#16a34a",
  negative: "#dc2626",
  neutral: "#f59e0b"
};

const defaultBatch = `I love this product, it is amazing
Worst experience ever, very disappointed
Delivery was okay and packaging was normal
The app is smooth and very helpful
The latest update ruined the app`;

async function apiCall(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {})
    },
    ...options
  });

  let data = null;
  try {
    data = await response.json();
  } catch {
    data = null;
  }

  if (!response.ok) {
    throw new Error(data?.detail || response.statusText || "API request failed");
  }

  return data;
}

function Card({ children, className = "" }) {
  return <div className={`card ${className}`}>{children}</div>;
}

function Stat({ icon: Icon, title, value, subtitle }) {
  return (
    <Card className="stat">
      <div className="statIcon">
        <Icon size={22} />
      </div>
      <div>
        <p>{title}</p>
        <h3>{value}</h3>
        <span>{subtitle}</span>
      </div>
    </Card>
  );
}

function App() {
  const [status, setStatus] = useState("checking");
  const [metrics, setMetrics] = useState(null);
  const [singleText, setSingleText] = useState("");
  const [singleResult, setSingleResult] = useState(null);
  const [batchText, setBatchText] = useState(defaultBatch);
  const [batchResult, setBatchResult] = useState(null);
  const [loading, setLoading] = useState("");

  async function checkBackend() {
    try {
      setStatus("checking");
      await apiCall("/health");
      setStatus("online");
    } catch {
      setStatus("offline");
    }
  }

  async function loadMetrics() {
    try {
      setLoading("metrics");
      const data = await apiCall("/metrics");
      setMetrics(data);
    } catch (err) {
      console.warn(err.message);
    } finally {
      setLoading("");
    }
  }

  async function trainModel() {
    try {
      setLoading("train");
      const data = await apiCall("/train", { method: "POST" });
      setMetrics(data.metrics);
      alert("Model trained successfully!");
    } catch (err) {
      alert("Training failed: " + err.message);
    } finally {
      setLoading("");
    }
  }

  async function predictSingle() {
    if (!singleText.trim()) {
      alert("Please enter a comment first.");
      return;
    }

    try {
      setLoading("single");
      const data = await apiCall("/predict", {
        method: "POST",
        body: JSON.stringify({ text: singleText })
      });
      setSingleResult(data);
      setSingleText("");
    } catch (err) {
      alert("Prediction failed: " + err.message);
    } finally {
      setLoading("");
    }
  }

  async function predictBatch() {
    const comments = batchText
      .split("\n")
      .map((line) => line.trim())
      .filter(Boolean);

    if (comments.length === 0) {
      alert("Please enter comments line by line.");
      return;
    }

    try {
      setLoading("batch");
      const data = await apiCall("/predict-batch", {
        method: "POST",
        body: JSON.stringify({ comments })
      });
      setBatchResult(data);
    } catch (err) {
      alert("Batch prediction failed: " + err.message);
    } finally {
      setLoading("");
    }
  }

  useEffect(() => {
    checkBackend();
    loadMetrics();
  }, []);

  const chartData = useMemo(() => {
    if (!batchResult?.summary) return [];
    return Object.entries(batchResult.summary).map(([name, value]) => ({
      name,
      value
    }));
  }, [batchResult]);

  const accuracy = metrics?.accuracy ? `${(metrics.accuracy * 100).toFixed(1)}%` : "Not trained";
  const total = batchResult?.total || 0;

  return (
    <div className="page">
      <header className="hero">
        <nav>
          <div className="logoBox">
            <Brain size={28} />
          </div>
          <div>
            <h1>SentimentAI Dashboard</h1>
            <p>Social Media Sentiment Analysis</p>
          </div>

          <div className={`status ${status}`}>
            <span />
            {status === "online" ? "Backend Online" : status === "offline" ? "Backend Offline" : "Checking Backend"}
          </div>
        </nav>

        <section className="heroGrid">
          <div>
            <div className="badge">
              <Sparkles size={16} />
              ML + NLP Project
            </div>
            <h2>Analyze social media comments as positive, negative, or neutral.</h2>
            <p>
              This frontend connects to your FastAPI backend and gives a clean,
              professional dashboard for prediction, metrics, and sentiment insights.
            </p>

            <div className="actions">
              <button onClick={trainModel} disabled={loading === "train"}>
                {loading === "train" ? <Loader2 className="spin" size={18} /> : <PlayCircle size={18} />}
                Train Model
              </button>
              <button className="ghost" onClick={() => { checkBackend(); loadMetrics(); }}>
                <RefreshCw size={18} />
                Refresh
              </button>
            </div>
          </div>

          <div className="apiBox">
            <Server size={34} />
            <p>Backend API</p>
            <h3>{API_BASE}</h3>
            <small>Swagger: {API_BASE}/docs</small>
          </div>
        </section>
      </header>

      <main>
        <section className="stats">
          <Stat icon={Server} title="API Status" value={status === "online" ? "Healthy" : "Offline"} subtitle="FastAPI backend" />
          <Stat icon={Activity} title="Accuracy" value={accuracy} subtitle="Latest model score" />
          <Stat icon={MessageSquareText} title="Analyzed" value={total} subtitle="Batch comments" />
          <Stat icon={Brain} title="Model" value="TF-IDF + LR" subtitle="Scikit-learn" />
        </section>

        {status === "offline" && (
          <div className="warning">
            Backend is not reachable. Start backend first using:
            <code>uvicorn app.main:app --reload</code>
          </div>
        )}

        <section className="grid two">
          <Card>
            <div className="cardHeader">
              <div>
                <h2>Single Prediction</h2>
                <p>Analyze one comment instantly.</p>
              </div>
              <MessageSquareText />
            </div>

            <textarea
              value={singleText}
              onChange={(e) => setSingleText(e.target.value)}
              placeholder="Example: I love this app, the service is amazing!"
            />

            <button className="wide" onClick={predictSingle} disabled={loading === "single"}>
              {loading === "single" ? <Loader2 className="spin" size={18} /> : <Brain size={18} />}
              Analyze Comment
            </button>

            {singleResult && (
              <div className={`result ${singleResult.sentiment}`}>
                <p>Predicted Sentiment</p>
                <h3>{singleResult.sentiment}</h3>
                <span>Confidence: {(singleResult.confidence * 100).toFixed(1)}%</span>
              </div>
            )}
          </Card>

          <Card>
            <div className="cardHeader">
              <div>
                <h2>Batch Analysis</h2>
                <p>Paste multiple comments, one per line.</p>
              </div>
              <BarChart3 />
            </div>

            <textarea
              className="big"
              value={batchText}
              onChange={(e) => setBatchText(e.target.value)}
            />

            <button className="wide" onClick={predictBatch} disabled={loading === "batch"}>
              {loading === "batch" ? <Loader2 className="spin" size={18} /> : <BarChart3 size={18} />}
              Analyze Batch
            </button>
          </Card>
        </section>

        <section className="grid two">
          <Card>
            <div className="cardHeader">
              <div>
                <h2>Sentiment Pie Chart</h2>
                <p>Distribution of analyzed comments.</p>
              </div>
              <Activity />
            </div>

            {chartData.length ? (
              <ResponsiveContainer width="100%" height={300}>
                <PieChart>
                  <Pie data={chartData} dataKey="value" nameKey="name" outerRadius={105} label>
                    {chartData.map((item) => (
                      <Cell key={item.name} fill={COLORS[item.name] || "#64748b"} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
            ) : (
              <div className="empty">Run batch analysis to show chart.</div>
            )}
          </Card>

          <Card>
            <div className="cardHeader">
              <div>
                <h2>Sentiment Bar Chart</h2>
                <p>Count by sentiment class.</p>
              </div>
              <BarChart3 />
            </div>

            {chartData.length ? (
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={chartData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar dataKey="value" radius={[12, 12, 0, 0]}>
                    {chartData.map((item) => (
                      <Cell key={item.name} fill={COLORS[item.name] || "#64748b"} />
                    ))}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="empty">No batch data yet.</div>
            )}
          </Card>
        </section>

        {batchResult?.predictions?.length > 0 && (
          <Card>
            <div className="cardHeader">
              <div>
                <h2>Latest Predictions</h2>
                <p>Detailed result table.</p>
              </div>
              <CheckCircle />
            </div>

            <div className="tableWrap">
              <table>
                <thead>
                  <tr>
                    <th>Comment</th>
                    <th>Sentiment</th>
                    <th>Confidence</th>
                  </tr>
                </thead>
                <tbody>
                  {batchResult.predictions.map((item, index) => (
                    <tr key={index}>
                      <td>{item.text}</td>
                      <td>
                        <span className={`tag ${item.sentiment}`}>{item.sentiment}</span>
                      </td>
                      <td>{(item.confidence * 100).toFixed(1)}%</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </Card>
        )}
      </main>
    </div>
  );
}

createRoot(document.getElementById("root")).render(<App />);
