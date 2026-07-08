import { useEffect, useRef, useState } from "react"
import ReactMarkdown from "react-markdown"
import remarkGfm from "remark-gfm"
import ApprovalCard from "./ApprovalCard"

function Avatar({ isUser }) {
  if (isUser) {
    return (
      <div className="w-7 h-7 rounded-full shrink-0 flex items-center justify-center
                       bg-[var(--panel-bg-strong)] border border-[var(--border)]">
        <svg viewBox="0 0 24 24" fill="none" stroke="var(--text-secondary)" strokeWidth="2"
             strokeLinecap="round" strokeLinejoin="round" className="w-[14px] h-[14px]">
          <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
          <circle cx="12" cy="7" r="4" />
        </svg>
      </div>
    )
  }

  return (
    <div className="w-7 h-7 rounded-full shrink-0"
         style={{
           background: "conic-gradient(from 200deg, #8b7cf6, #5b93f5, #22d3c4, #f5a742, #fb7185, #8b7cf6)",
           padding: "2px",
         }}>
      <div className="w-full h-full rounded-full flex items-center justify-center"
           style={{ background: "var(--bg-void)" }}>
        <div className="w-2 h-2 rounded-full"
             style={{ background: "conic-gradient(from 200deg, #8b7cf6, #5b93f5, #22d3c4, #f5a742, #fb7185)" }} />
      </div>
    </div>
  )
}

function Bubble({ role, content, streaming, time }) {
  const isUser = role === "user"
  const [revealed, setRevealed] = useState(streaming ? "" : content)

  useEffect(() => {
    if (!streaming) {
      setRevealed(content)
      return
    }

    let i = 0
    const chunkSize = Math.max(2, Math.round(content.length / 120))

    const interval = setInterval(() => {
      i += chunkSize
      setRevealed(content.slice(0, i))
      if (i >= content.length) clearInterval(interval)
    }, 12)

    return () => clearInterval(interval)
    // Only run once when this bubble first mounts (new message).
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  return (
    <div className={`flex gap-2.5 ${isUser ? "justify-end" : "justify-start"}`}>
      {!isUser && <Avatar isUser={false} />}
      <div
        className={`glass-panel px-4 py-3 max-w-[70%] text-[14px] leading-relaxed
                    ${isUser ? "bg-[var(--panel-bg-strong)]" : ""}`}
      >
        {isUser ? (
          content
        ) : (
          <div className="markdown-body">
            <ReactMarkdown remarkPlugins={[remarkGfm]}>{revealed}</ReactMarkdown>
          </div>
        )}
        {time && (
          <p className="text-[10.5px] text-[var(--text-muted)] mt-1.5 mb-0">{time}</p>
        )}
      </div>
      {isUser && <Avatar isUser={true} />}
    </div>
  )
}

export default function ChatPanel({
  messages,
  onSend,
  loading,
  pendingAction,
  onApprove,
  onReject,
  resumeBusy,
}) {
  const [input, setInput] = useState("")
  const scrollRef = useRef(null)

  useEffect(() => {
    scrollRef.current?.scrollTo({ top: scrollRef.current.scrollHeight, behavior: "smooth" })
  }, [messages, loading, pendingAction])

  function handleSubmit(e) {
    e.preventDefault()
    const trimmed = input.trim()
    if (!trimmed || loading || pendingAction) return
    onSend(trimmed)
    setInput("")
  }

  const isEmpty = messages.length === 0

  return (
    <div className="flex flex-col h-full">
      {isEmpty && !pendingAction && (
        <div className="flex-1 flex items-center">
          <h2 className="text-[32px] font-extrabold text-[var(--text-primary)]/90">
            What do you want to know about your business?
          </h2>
        </div>
      )}

      {(!isEmpty || pendingAction) && (
        <div ref={scrollRef} className="flex-1 overflow-y-auto flex flex-col gap-3 pr-1 pb-2">
          {messages.map((m, i) => (
            <Bubble
              key={i}
              role={m.role}
              content={m.content}
              time={m.time}
              streaming={m.role === "assistant" && i === messages.length - 1}
            />
          ))}

          {loading && (
            <div className="flex gap-2.5 justify-start">
              <Avatar isUser={false} />
              <div className="glass-panel px-4 py-3.5 flex items-center gap-1.5">
                <span className="thinking-dot" />
                <span className="thinking-dot" />
                <span className="thinking-dot" />
              </div>
            </div>
          )}

          {pendingAction && (
            <ApprovalCard
              pendingAction={pendingAction}
              onApprove={onApprove}
              onReject={onReject}
              busy={resumeBusy}
            />
          )}
        </div>
      )}

      <form onSubmit={handleSubmit} className="mt-4 flex items-center gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder={
            pendingAction
              ? "Resolve the pending approval above first…"
              : "Ask anything about your retail business…"
          }
          disabled={!!pendingAction}
          className="flex-1 glass-panel bg-[var(--panel-bg-strong)] px-4 py-3.5
                     text-[14px] text-[var(--text-primary)] placeholder:text-[var(--text-muted)]
                     outline-none focus:border-[var(--accent-supervisor)] disabled:opacity-50"
        />
        <button
          type="submit"
          disabled={loading || !!pendingAction}
          className="w-11 h-11 shrink-0 rounded-[12px] bg-[var(--accent-supervisor)]
                     text-[#0b0b12] flex items-center justify-center
                     disabled:opacity-50 hover:brightness-110 transition"
        >
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4"
               strokeLinecap="round" strokeLinejoin="round" className="w-5 h-5">
            <path d="M12 19V5" />
            <path d="m5 12 7-7 7 7" />
          </svg>
        </button>
      </form>
    </div>
  )
}
