import { useEffect, useState } from "react"
import Sidebar from "./components/Sidebar"
import ChatPanel from "./components/ChatPanel"
import InsightsPanel from "./components/InsightsPanel"
import StatusPanel from "./components/StatusPanel"
import TimelinePanel from "./components/TimelinePanel"
import KpiCards from "./components/KpiCards"
import ThemeToggle from "./components/ThemeToggle"
import { sendChatMessage, fetchInsights, resumeAction } from "./lib/api"

const CLIENT = { name: "Northwind", company: "Northwind Traders", role: "Manager" }

function nowTime() {
  return new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" })
}

export default function App() {
  const [theme, setTheme] = useState(() => localStorage.getItem("rai-theme") || "dark")

  useEffect(() => {
    document.documentElement.setAttribute("data-theme", theme)
    localStorage.setItem("rai-theme", theme)
  }, [theme])

  function toggleTheme() {
    setTheme((t) => (t === "dark" ? "light" : "dark"))
  }

  const [threadId, setThreadId] = useState(null)
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [status, setStatus] = useState("Ready")
  const [currentAgent, setCurrentAgent] = useState("Supervisor")
  const [timeline, setTimeline] = useState([])
  const [requestCount, setRequestCount] = useState(0)

  const [insights, setInsights] = useState(null)
  const [insightsLoading, setInsightsLoading] = useState(true)
  const [insightsError, setInsightsError] = useState(null)

  const [pendingAction, setPendingAction] = useState(null)
  const [resumeBusy, setResumeBusy] = useState(false)

  async function loadInsights() {
    setInsightsLoading(true)
    setInsightsError(null)
    try {
      const data = await fetchInsights()
      setInsights(data)
    } catch (err) {
      setInsightsError(err.message)
    } finally {
      setInsightsLoading(false)
    }
  }

  useEffect(() => {
    loadInsights()
  }, [])

  async function handleSend(text) {
    setMessages((prev) => [...prev, { role: "user", content: text, time: nowTime() }])
    setRequestCount((c) => c + 1)
    setLoading(true)
    setStatus("Running")
    setCurrentAgent("Supervisor")
    setTimeline((prev) => [...prev, { detail: "Request received", time: nowTime() }])

    try {
      const res = await sendChatMessage({ message: text, threadId })

      if (!threadId) setThreadId(res.thread_id)

      if (res.interrupted) {
        setStatus("Waiting for approval")
        setCurrentAgent("Action")
        setTimeline((prev) => [...prev, { detail: "Action → Waiting Approval", time: nowTime() }])
        setPendingAction(res.pending_action)
        return
      }

      processCompletedResponse(res)

    } catch (err) {
      setStatus("Error")
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: `Something went wrong: ${err.message}`, time: nowTime() },
      ])
    } finally {
      setLoading(false)
    }
  }

  function processCompletedResponse(res) {
    const newTimelineSteps = []

    for (const step of res.trace) {
      newTimelineSteps.push({
        detail: step.type === "route" ? `Supervisor → ${step.agent}` : `${step.agent} → Completed`,
        time: nowTime(),
      })
      if (step.type === "route") setCurrentAgent(step.agent)
    }

    setTimeline((prev) => [...prev, ...newTimelineSteps])
    setMessages((prev) => [...prev, { role: "assistant", content: res.reply, time: nowTime() }])
    setStatus("Completed")
    loadInsights()
  }

  async function handleApprove(editedArguments) {
    setResumeBusy(true)
    try {
      const res = await resumeAction({
        threadId,
        decision: "approve",
        editedArguments,
      })

      setPendingAction(null)

      if (res.interrupted) {
        // Shouldn't normally happen twice in a row, but handle it.
        setStatus("Waiting for approval")
        setPendingAction(res.pending_action)
        return
      }

      processCompletedResponse(res)
    } catch (err) {
      setStatus("Error")
      setPendingAction(null)
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: `Something went wrong: ${err.message}`, time: nowTime() },
      ])
    } finally {
      setResumeBusy(false)
    }
  }

  async function handleReject() {
    setResumeBusy(true)
    try {
      const res = await resumeAction({ threadId, decision: "reject" })
      setPendingAction(null)
      processCompletedResponse(res)
    } catch (err) {
      setStatus("Error")
      setPendingAction(null)
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: `Something went wrong: ${err.message}`, time: nowTime() },
      ])
    } finally {
      setResumeBusy(false)
    }
  }

  function handleClear() {
    setMessages([])
    setTimeline([])
    setRequestCount(0)
    setStatus("Ready")
    setCurrentAgent("Supervisor")
    setThreadId(null)
    setPendingAction(null)
  }

  return (
    <div className="flex h-screen w-screen overflow-hidden relative">
      <div className="aurora" />

      <Sidebar
        client={CLIENT}
        threadId={threadId ?? "not started yet"}
        requestCount={requestCount}
        status={status}
        currentAgent={currentAgent}
        onClear={handleClear}
      />

      <main className="flex-1 overflow-y-auto relative z-[1] px-10 py-9">
        <div className="max-w-[1450px] mx-auto flex flex-col gap-6">
          <header className="flex items-start justify-between">
            <div>
              <p className="text-[12px] font-bold tracking-[.14em] uppercase text-[var(--accent-supervisor)] mb-1">
                Multi-Agent Retail Platform
              </p>
              <h1 className="text-[38px] font-extrabold leading-tight">Retail AI Assistant</h1>
              <p className="text-[15px] text-[var(--text-secondary)] mt-1.5">
                Ask about inventory, sales, or reports — routed automatically to the right agent.
              </p>
            </div>
            <ThemeToggle theme={theme} onToggle={toggleTheme} />
          </header>

          <KpiCards
            requests={requestCount}
            agent={currentAgent}
            memory={threadId ? "Active" : "Inactive"}
            status={status}
          />

          <div className="grid grid-cols-[2.2fr_1fr] gap-6 items-start">
            <section>
              <h2 className="text-[15px] font-bold mb-3">Conversation</h2>
              <div className="glass-panel p-5 h-[520px] flex flex-col">
                <ChatPanel
                  messages={messages}
                  onSend={handleSend}
                  loading={loading}
                  pendingAction={pendingAction}
                  onApprove={handleApprove}
                  onReject={handleReject}
                  resumeBusy={resumeBusy}
                />
              </div>
            </section>

            <section className="flex flex-col gap-6">
              <InsightsPanel data={insights} loading={insightsLoading} error={insightsError} />

              <div>
                <h2 className="text-[15px] font-bold mb-3">Agent Status</h2>
                <StatusPanel currentAgent={currentAgent} status={status} />
              </div>

              <div>
                <h2 className="text-[15px] font-bold mb-3">Execution Timeline</h2>
                <TimelinePanel steps={timeline} />
              </div>
            </section>
          </div>
        </div>
      </main>
    </div>
  )
}
