import React, { useEffect, useState } from "react";
import { createRoot } from "react-dom/client";
import { CheckCircle2, Clock3, Database, LogOut, MessageSquare, Plus, RefreshCw, Shield } from "lucide-react";
import { api, clearToken, getToken, setToken } from "./api/client";
import "./styles.css";

function AuthScreen({ onLogin }) {
  const [mode, setMode] = useState("login");
  const [form, setForm] = useState({ name: "", email: "", password: "" });
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setError("");
    try {
      if (mode === "register") {
        await api("/auth/register", { method: "POST", body: JSON.stringify(form) });
      }
      const data = await api("/auth/login", {
        method: "POST",
        body: JSON.stringify({ email: form.email, password: form.password }),
      });
      setToken(data.access_token);
      onLogin();
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main className="auth-layout">
      <section className="auth-panel">
        <div className="brand-row">
          <Shield size={28} />
          <div>
            <h1>Sistema Distribuido</h1>
            <p>FastAPI, React, Redis, RabbitMQ e Celery</p>
          </div>
        </div>

        <div className="tabs">
          <button className={mode === "login" ? "active" : ""} onClick={() => setMode("login")}>Login</button>
          <button className={mode === "register" ? "active" : ""} onClick={() => setMode("register")}>Cadastro</button>
        </div>

        <form onSubmit={submit} className="form">
          {mode === "register" && (
            <label>
              Nome
              <input value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} required />
            </label>
          )}
          <label>
            E-mail
            <input type="email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required />
          </label>
          <label>
            Senha
            <input type="password" minLength={6} value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} required />
          </label>
          {error && <p className="error">{error}</p>}
          <button className="primary" type="submit">{mode === "login" ? "Entrar" : "Cadastrar e entrar"}</button>
        </form>
      </section>
    </main>
  );
}

function Stat({ icon: Icon, label, value }) {
  return (
    <article className="stat-card">
      <Icon size={22} />
      <span>{label}</span>
      <strong>{value}</strong>
    </article>
  );
}

function App() {
  const [logged, setLogged] = useState(Boolean(getToken()));
  const [dashboard, setDashboard] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [form, setForm] = useState({ title: "", description: "" });
  const [error, setError] = useState("");

  async function loadData() {
    if (!getToken()) return;
    setError("");
    try {
      const [dash, taskList] = await Promise.all([api("/dashboard"), api("/tasks")]);
      setDashboard(dash);
      setTasks(taskList);
    } catch (err) {
      setError(err.message);
      if (err.message.includes("Token")) {
        clearToken();
        setLogged(false);
      }
    }
  }

  async function createTask(event) {
    event.preventDefault();
    try {
      await api("/tasks", { method: "POST", body: JSON.stringify(form) });
      setForm({ title: "", description: "" });
      await loadData();
    } catch (err) {
      setError(err.message);
    }
  }

  useEffect(() => {
    loadData();
  }, [logged]);

  if (!logged) {
    return <AuthScreen onLogin={() => setLogged(true)} />;
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <h1>Gestao de Tarefas Distribuidas</h1>
          <p>Dashboard com API REST, cache Redis e processamento por RabbitMQ/Celery.</p>
        </div>
        <div className="actions">
          <button className="icon-button" onClick={loadData} title="Atualizar"><RefreshCw size={18} /></button>
          <button className="icon-button" onClick={() => { clearToken(); setLogged(false); }} title="Sair"><LogOut size={18} /></button>
        </div>
      </header>

      {error && <p className="error">{error}</p>}

      <section className="stats-grid">
        <Stat icon={Database} label="Total" value={dashboard?.total ?? 0} />
        <Stat icon={Clock3} label="Pendentes" value={dashboard?.pending ?? 0} />
        <Stat icon={MessageSquare} label="Processando" value={dashboard?.processing ?? 0} />
        <Stat icon={CheckCircle2} label="Concluidas" value={dashboard?.done ?? 0} />
      </section>

      <section className="content-grid">
        <form className="panel form" onSubmit={createTask}>
          <h2>Nova tarefa</h2>
          <label>
            Titulo
            <input value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} required minLength={3} />
          </label>
          <label>
            Descricao
            <textarea value={form.description} onChange={(e) => setForm({ ...form, description: e.target.value })} required minLength={5} />
          </label>
          <button className="primary" type="submit"><Plus size={18} /> Criar tarefa</button>
        </form>

        <section className="panel">
          <div className="panel-title">
            <h2>Tarefas</h2>
            <span>Fonte dashboard: {dashboard?.source || "database"}</span>
          </div>
          <div className="task-list">
            {tasks.map((task) => (
              <article className="task-card" key={task.id}>
                <div>
                  <h3>{task.title}</h3>
                  <p>{task.description}</p>
                  {task.result && <small>{task.result}</small>}
                </div>
                <span className={`status ${task.status}`}>{task.status}</span>
              </article>
            ))}
            {tasks.length === 0 && <p className="empty">Nenhuma tarefa criada ainda.</p>}
          </div>
        </section>
      </section>
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
