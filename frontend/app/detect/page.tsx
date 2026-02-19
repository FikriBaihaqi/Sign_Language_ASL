"use client";

import { useState, type FormEvent, type ChangeEvent } from "react";
import { detectImage } from "@/lib/api";

type DetectResponse = {
  detected: boolean;
  label: string | null;
  confidence: number;
};

export default function DetectPage() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<DetectResponse | null>(null);
  const [error, setError] = useState<string>("");

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const data = await detectImage(file);
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Terjadi kesalahan");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="card">
      <h2>Deteksi Gambar</h2>
      <p className="muted">Upload 1 gambar gesture untuk diproses model.</p>

      <form onSubmit={onSubmit}>
        <label>Pilih Gambar</label>
        <input
          type="file"
          accept="image/*"
          onChange={(e: ChangeEvent<HTMLInputElement>) => setFile(e.target.files?.[0] ?? null)}
        />
        <div style={{ marginTop: 12 }}>
          <button type="submit" disabled={!file || loading}>
            {loading ? "Memproses..." : "Deteksi"}
          </button>
        </div>
      </form>

      {error && <p style={{ color: "#b91c1c" }}>{error}</p>}

      {result && (
        <div className="card" style={{ marginTop: 16 }}>
          <p><strong>Status:</strong> {result.detected ? "Terdeteksi" : "Tidak terdeteksi"}</p>
          <p><strong>Label:</strong> {result.label ?? "-"}</p>
          <p><strong>Confidence:</strong> {result.confidence}%</p>
        </div>
      )}
    </section>
  );
}
