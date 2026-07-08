import { useState } from "react"

function labelize(key) {
  return key
    .replace(/_/g, " ")
    .replace(/\b\w/g, (c) => c.toUpperCase())
}

export default function ApprovalCard({ pendingAction, onApprove, onReject, busy }) {
  const [values, setValues] = useState(() => ({ ...pendingAction.arguments }))

  function updateField(key, raw) {
    // Keep numbers numeric so the backend tool gets the right type.
    const original = pendingAction.arguments[key]
    const parsed =
      typeof original === "number" && raw !== "" && !Number.isNaN(Number(raw))
        ? Number(raw)
        : raw

    setValues((prev) => ({ ...prev, [key]: parsed }))
  }

  return (
    <div className="glass-panel p-5 border-[var(--accent-sales)]/40">
      <div className="flex items-center gap-2 mb-1">
        <span className="w-2 h-2 rounded-full bg-[var(--accent-sales)] pulse-dot" />
        <span className="text-[13px] font-bold uppercase tracking-wide text-[var(--accent-sales)]">
          Approval Needed
        </span>
      </div>

      <p className="text-[14px] text-[var(--text-secondary)] mb-4">
        The Action Agent wants to run{" "}
        <span className="font-mono-data text-[var(--text-primary)]">{pendingAction.tool}</span>.
        Review the values below, edit anything that's wrong, then approve or reject.
      </p>

      <div className="flex flex-col gap-2.5 mb-4">
        {Object.entries(values).map(([key, value]) => (
          <label key={key} className="flex flex-col gap-1">
            <span className="text-[11px] font-semibold uppercase tracking-wide text-[var(--text-muted)]">
              {labelize(key)}
            </span>
            <input
              value={value ?? ""}
              onChange={(e) => updateField(key, e.target.value)}
              disabled={busy}
              className="glass-panel bg-[var(--panel-bg-strong)] px-3 py-2 text-[13.5px]
                         text-[var(--text-primary)] outline-none
                         focus:border-[var(--accent-supervisor)] disabled:opacity-50"
            />
          </label>
        ))}
      </div>

      <div className="flex gap-2.5">
        <button
          onClick={() => onApprove(values)}
          disabled={busy}
          className="flex-1 py-2.5 rounded-[10px] font-bold text-[#0b0b12]
                     bg-[var(--accent-positive)] hover:brightness-110
                     transition disabled:opacity-50"
        >
          {busy ? "Working…" : "Approve"}
        </button>
        <button
          onClick={onReject}
          disabled={busy}
          className="flex-1 py-2.5 rounded-[10px] font-bold text-[var(--text-primary)]
                     bg-[var(--panel-bg-strong)] border border-[var(--border)]
                     hover:bg-white/10 transition disabled:opacity-50"
        >
          Reject
        </button>
      </div>
    </div>
  )
}
