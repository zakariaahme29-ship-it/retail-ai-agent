const BRAND_ICON = (
  <svg viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2"
       strokeLinecap="round" strokeLinejoin="round" className="w-[18px] h-[18px]">
    <path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z" />
    <path d="M3 6h18" />
    <path d="M16 10a4 4 0 0 1-8 0" />
  </svg>
)

function Field({ label, value }) {
  return (
    <p className="text-[13.5px] text-[var(--text-secondary)] mb-0.5">
      <span className="font-semibold text-[var(--text-primary)]">{label}</span>
      {" — "}{value}
    </p>
  )
}

function SectionLabel({ children }) {
  return (
    <p className="text-[11px] font-bold tracking-[.08em] uppercase text-[var(--text-muted)] mb-1.5">
      {children}
    </p>
  )
}

export default function Sidebar({ client, threadId, requestCount, status, currentAgent, onClear }) {
  return (
    <aside className="w-[280px] shrink-0 h-full border-r border-[var(--border-soft)]
                       bg-[var(--bg-void-2)] px-6 py-6 flex flex-col gap-6 overflow-y-auto">
      <div className="flex items-center gap-2.5">
        <div className="w-[34px] h-[34px] rounded-[10px] flex items-center justify-center
                         bg-gradient-to-br from-[var(--accent-supervisor)] to-[var(--accent-inventory)]">
          {BRAND_ICON}
        </div>
        <span className="text-[16px] font-extrabold">Retail AI</span>
      </div>

      <hr className="border-[var(--border-soft)]" />

      <div>
        <SectionLabel>Client</SectionLabel>
        <Field label="Name" value={client.name} />
        <Field label="Company" value={client.company} />
        <Field label="Role" value={client.role} />
      </div>

      <hr className="border-[var(--border-soft)]" />

      <div>
        <SectionLabel>Conversation</SectionLabel>
        <div className="bg-black/40 border border-[var(--border-soft)] rounded-[10px]
                         px-3 py-2 font-mono-data text-[11px] text-[var(--accent-supervisor)]
                         truncate mb-2">
          {threadId}
        </div>
        <Field label="Requests" value={requestCount} />
      </div>

      <hr className="border-[var(--border-soft)]" />

      <div>
        <SectionLabel>Current Status</SectionLabel>
        <p className="text-[14px] font-bold mb-0.5">{status}</p>
        <Field label="Agent" value={currentAgent} />
      </div>

      <div className="mt-auto pt-4">
        <button
          onClick={onClear}
          className="w-full py-2.5 rounded-[10px] font-bold text-[#0b0b12]
                     bg-[var(--accent-supervisor)] hover:brightness-110
                     transition shadow-sm"
        >
          Clear Conversation
        </button>
      </div>
    </aside>
  )
}
