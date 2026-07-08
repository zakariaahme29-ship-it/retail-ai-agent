const AGENTS = [
  { name: "Supervisor", color: "#818cf8" },
  { name: "Inventory", color: "#2dd4bf" },
  { name: "Sales", color: "#fbbf24" },
  { name: "Report", color: "#fb7185" },
  { name: "Action", color: "#f87171" },
]

const BADGE_STYLES = {
  Idle: { color: "#9aa1ac", bg: "rgba(154,161,172,.12)" },
  Running: { color: "#818cf8", bg: "rgba(129,140,248,.14)" },
  Completed: { color: "#4ade80", bg: "rgba(74,222,128,.14)" },
  "Waiting for approval": { color: "#fbbf24", bg: "rgba(251,191,36,.14)" },
  Error: { color: "#f87171", bg: "rgba(248,113,113,.14)" },
}

export default function StatusPanel({ currentAgent, status }) {
  return (
    <div className="glass-panel p-4">
      {AGENTS.map((agent) => {
        const isActive = agent.name === currentAgent
        const label = isActive && BADGE_STYLES[status] ? status : "Idle"
        const badge = BADGE_STYLES[label] ?? BADGE_STYLES.Idle
        const pulsing = isActive && (label === "Running" || label === "Waiting for approval")

        return (
          <div key={agent.name} className="flex items-center justify-between py-2">
            <div className="flex items-center gap-2.5 text-[13.5px] font-semibold">
              <span
                className={`w-[9px] h-[9px] rounded-full ${pulsing ? "pulse-dot" : ""}`}
                style={{ background: agent.color, color: agent.color }}
              />
              {agent.name}
            </div>
            <span
              className="text-[11.5px] font-bold px-2.5 py-0.5 rounded-full"
              style={{ color: badge.color, background: badge.bg }}
            >
              {label}
            </span>
          </div>
        )
      })}
    </div>
  )
}
