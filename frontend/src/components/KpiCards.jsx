const ICONS = {
  requests: (
    <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z" />
  ),
  agent: (
    <>
      <rect x="3" y="11" width="18" height="10" rx="2" />
      <circle cx="12" cy="5" r="2" />
      <path d="M12 7v4" /><path d="M8 16h.01" /><path d="M16 16h.01" />
    </>
  ),
  memory: (
    <>
      <ellipse cx="12" cy="5" rx="8" ry="3" />
      <path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5" />
      <path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6" />
    </>
  ),
  status: <path d="M22 12h-4l-3 9L9 3l-3 9H2" />,
}

const COLORS = {
  requests: "#818cf8",
  agent: "#2dd4bf",
  memory: "#fbbf24",
  status: "#4ade80",
}

function Card({ icon, label, value }) {
  const color = COLORS[icon]

  return (
    <div className="glass-panel px-4 py-3.5 flex items-center gap-3.5">
      <div
        className="w-11 h-11 rounded-[10px] flex items-center justify-center shrink-0"
        style={{ background: `${color}1a`, color }}
      >
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round" className="w-[22px] h-[22px]">
          {ICONS[icon]}
        </svg>
      </div>
      <div>
        <p className="text-[12px] font-semibold uppercase tracking-wide text-[var(--text-secondary)] mb-0.5">
          {label}
        </p>
        <p className="text-[22px] font-extrabold leading-tight">{value}</p>
      </div>
    </div>
  )
}

export default function KpiCards({ requests, agent, memory, status }) {
  return (
    <div className="grid grid-cols-4 gap-4">
      <Card icon="requests" label="Requests" value={requests} />
      <Card icon="agent" label="Current Agent" value={agent} />
      <Card icon="memory" label="Memory" value={memory} />
      <Card icon="status" label="Status" value={status} />
    </div>
  )
}
