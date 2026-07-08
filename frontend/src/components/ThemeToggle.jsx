export default function ThemeToggle({ theme, onToggle }) {
  const isDark = theme === "dark"

  return (
    <button
      onClick={onToggle}
      aria-label="Toggle color theme"
      className="w-9 h-9 rounded-full flex items-center justify-center
                 border border-[var(--border)] bg-[var(--panel-bg-strong)]
                 hover:brightness-110 transition shrink-0"
    >
      {isDark ? (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round"
             className="w-[16px] h-[16px] text-[var(--accent-sales)]">
          <circle cx="12" cy="12" r="4" />
          <path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
        </svg>
      ) : (
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round"
             className="w-[16px] h-[16px] text-[var(--accent-supervisor)]">
          <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79Z" />
        </svg>
      )}
    </button>
  )
}
