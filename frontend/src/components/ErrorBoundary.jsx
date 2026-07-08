import { Component } from "react"

export default class ErrorBoundary extends Component {
  constructor(props) {
    super(props)
    this.state = { error: null }
  }

  static getDerivedStateFromError(error) {
    return { error }
  }

  componentDidCatch(error, info) {
    // Surface it in the browser console too, with the component stack.
    console.error("UI crashed:", error, info?.componentStack)
  }

  render() {
    if (this.state.error) {
      return (
        <div className="fixed inset-0 flex items-center justify-center p-8 z-50"
             style={{ background: "var(--bg-void)" }}>
          <div className="glass-panel p-6 max-w-[560px] w-full">
            <p className="text-[13px] font-bold uppercase tracking-wide text-[var(--accent-action)] mb-2">
              Something broke in the UI
            </p>
            <p className="text-[13.5px] text-[var(--text-secondary)] mb-3">
              This is the actual error — copy it and send it over, it tells us exactly
              what to fix:
            </p>
            <pre className="text-[12px] font-mono-data whitespace-pre-wrap break-words
                             bg-black/30 border border-[var(--border)] rounded-[10px] p-3
                             text-[var(--accent-report)] max-h-[240px] overflow-y-auto">
              {String(this.state.error?.stack || this.state.error?.message || this.state.error)}
            </pre>
            <button
              onClick={() => window.location.reload()}
              className="mt-4 w-full py-2.5 rounded-[10px] font-bold text-[#0b0b12]
                         bg-[var(--accent-supervisor)] hover:brightness-110 transition"
            >
              Reload
            </button>
          </div>
        </div>
      )
    }

    return this.props.children
  }
}
