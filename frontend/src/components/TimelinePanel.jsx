export default function TimelinePanel({ steps }) {
  if (!steps || steps.length === 0) {
    return (
      <div className="glass-panel p-4">
        <p className="text-[12px] text-[var(--text-muted)]">No activity yet.</p>
      </div>
    )
  }

  const recent = steps.slice(-12)

  return (
    <div className="glass-panel p-4">
      {recent.map((step, i) => (
        <div key={i} className="flex items-start gap-3">
          <div className="flex flex-col items-center w-2.5">
            <div className="w-2 h-2 rounded-full bg-[var(--accent-supervisor)] mt-1.5" />
            {i !== recent.length - 1 && (
              <div className="w-[1.5px] flex-1 bg-[var(--border)] my-0.5 min-h-[18px]" />
            )}
          </div>
          <div className="pb-1">
            <div className="text-[13px] font-semibold">{step.detail}</div>
            <div className="text-[11px] text-[var(--text-muted)] font-mono-data">{step.time}</div>
          </div>
        </div>
      ))}
    </div>
  )
}
