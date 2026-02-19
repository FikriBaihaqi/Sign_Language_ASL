"use client";

import { useEffect, useState, type ChangeEvent } from "react";
import { fetchSessions, startSession, stopSession } from "@/lib/api";

type Session = {
  id: number;
  session_name: string;
  status: string;
  total_frames: number;
  total_gestures: number;
  start_time: string;
  end_time: string | null;
};

export default function SessionsPage() {
  const [sessions, setSessions] = useState<Session[]>([]);
  const [sessionName, setSessionName] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function loadSessions() {
    setError("");
    try {
      const data = await fetchSessions();
      setSessions(data.sessions ?? []);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Gagal load sessions");
    }
  }

  async function onStart() {
    setLoading(true);
    setError("");
    try {
      await startSession(sessionName.trim() || "Session NextJS");
      setSessionName("");
      await loadSessions();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Gagal start session");
    } finally {
      setLoading(false);
    }
  }

  async function onStop(id: number) {
    setLoading(true);
    setError("");
    try {
      await stopSession(id);
      await loadSessions();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Gagal stop session");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    loadSessions();
  }, []);

  return (
    <section>
      <div className="card">
        <h2>Session Management</h2>
        <p className="muted">Data session disimpan ke SQL database melalui backend API.</p>

        <label>Nama Session</label>
        <input
          type="text"
          value={sessionName}
          onChange={(e: ChangeEvent<HTMLInputElement>) => setSessionName(e.target.value)}
          placeholder="Contoh: Session Pagi"
        />

        <div style={{ display: "flex", gap: 10, marginTop: 12 }}>
          <button onClick={onStart} disabled={loading}>Mulai Session</button>
          <button onClick={loadSessions} disabled={loading}>Refresh</button>
        </div>

        {error && <p style={{ color: "#b91c1c" }}>{error}</p>}
      </div>

      <div className="card">
        <h3>Riwayat Session</h3>
        {sessions.length === 0 && <p className="muted">Belum ada session.</p>}

        {sessions.map((session) => (
          <div key={session.id} className="card" style={{ marginBottom: 10 }}>
            <p><strong>{session.session_name}</strong> ({session.status})</p>
            <p className="muted">Frames: {session.total_frames} | Gestures: {session.total_gestures}</p>
            <p className="muted">Mulai: {new Date(session.start_time).toLocaleString("id-ID")}</p>
            {session.end_time && (
              <p className="muted">Selesai: {new Date(session.end_time).toLocaleString("id-ID")}</p>
            )}
            {session.status === "recording" && (
              <button onClick={() => onStop(session.id)} disabled={loading}>Stop Session</button>
            )}
          </div>
        ))}
      </div>
    </section>
  );
}
