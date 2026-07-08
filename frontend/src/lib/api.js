// In local dev, "/api" goes through the Vite proxy (vite.config.js) to
// localhost:8000. In production, the frontend and backend are usually
// deployed separately, so set VITE_API_BASE to the backend's real URL
// (e.g. https://your-backend.onrender.com/api) at build time.
const BASE = import.meta.env.VITE_API_BASE || "/api"

export async function sendChatMessage({ message, threadId, clientName, companyName, userRole }) {
  const res = await fetch(`${BASE}/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      message,
      thread_id: threadId ?? null,
      client_name: clientName ?? "Northwind",
      company_name: companyName ?? "Northwind Traders",
      user_role: userRole ?? "Manager",
    }),
  })

  if (!res.ok) {
    const body = await res.json().catch(() => ({}))
    throw new Error(body.detail || `Request failed (${res.status})`)
  }

  return res.json()
}

export async function fetchInsights() {
  const res = await fetch(`${BASE}/insights`)

  if (!res.ok) {
    const body = await res.json().catch(() => ({}))
    throw new Error(body.detail || `Request failed (${res.status})`)
  }

  return res.json()
}

export async function resumeAction({ threadId, decision, editedArguments, clientName, companyName, userRole }) {
  const res = await fetch(`${BASE}/chat/resume`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      thread_id: threadId,
      decision,
      edited_arguments: editedArguments ?? null,
      client_name: clientName ?? "Northwind",
      company_name: companyName ?? "Northwind Traders",
      user_role: userRole ?? "Manager",
    }),
  })

  if (!res.ok) {
    const body = await res.json().catch(() => ({}))
    throw new Error(body.detail || `Request failed (${res.status})`)
  }

  return res.json()
}
