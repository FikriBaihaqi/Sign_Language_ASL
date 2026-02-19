export const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:5000/api";

export async function fetchSessions() {
  const response = await fetch(`${API_URL}/sessions`, { cache: "no-store" });
  if (!response.ok) throw new Error("Gagal mengambil sessions");
  return response.json();
}

export async function startSession(sessionName: string) {
  const response = await fetch(`${API_URL}/sessions/start`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_name: sessionName })
  });
  if (!response.ok) throw new Error("Gagal memulai session");
  return response.json();
}

export async function stopSession(sessionId: number) {
  const response = await fetch(`${API_URL}/sessions/stop`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId })
  });
  if (!response.ok) throw new Error("Gagal menghentikan session");
  return response.json();
}

export async function detectImage(file: File) {
  const form = new FormData();
  form.append("image", file);

  const response = await fetch(`${API_URL}/detect`, {
    method: "POST",
    body: form
  });

  if (!response.ok) throw new Error("Gagal melakukan deteksi");
  return response.json();
}
