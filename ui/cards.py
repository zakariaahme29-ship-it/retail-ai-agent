import streamlit as st


# Small inline SVG icons (stroke-based, single color via currentColor).
ICONS = {
    "requests": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
        stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
    </svg>""",
    "agent": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
        stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <rect x="3" y="11" width="18" height="10" rx="2"/>
        <circle cx="12" cy="5" r="2"/>
        <path d="M12 7v4"/><path d="M8 16h.01"/><path d="M16 16h.01"/>
    </svg>""",
    "memory": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
        stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <ellipse cx="12" cy="5" rx="8" ry="3"/>
        <path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/>
        <path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>
    </svg>""",
    "status": """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
        stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 12h-4l-3 9L9 3l-3 9H2"/>
    </svg>""",
}

CARD_COLORS = {
    "requests": "#6366f1",
    "agent": "#0d9488",
    "memory": "#d97706",
    "status": "#16a34a",
}


def _kpi_html(icon_key: str, label: str, value: str) -> str:

    color = CARD_COLORS[icon_key]
    icon = ICONS[icon_key]

    return f"""
<div class="rai-kpi">
    <div class="rai-kpi-icon" style="background:{color}1a; color:{color};">
        {icon}
    </div>
    <div>
        <p class="rai-kpi-label">{label}</p>
        <p class="rai-kpi-value">{value}</p>
    </div>
</div>
"""


def render_cards(ui):

    requests = st.session_state.request_count

    agent = st.session_state.current_agent

    status = st.session_state.status

    memory = "Active" if st.session_state.thread_id else "Inactive"

    ui["card_requests"].container(border=True).markdown(
        _kpi_html("requests", "Requests", str(requests)),
        unsafe_allow_html=True,
    )

    ui["card_agent"].container(border=True).markdown(
        _kpi_html("agent", "Current Agent", agent),
        unsafe_allow_html=True,
    )

    ui["card_memory"].container(border=True).markdown(
        _kpi_html("memory", "Memory", memory),
        unsafe_allow_html=True,
    )

    ui["card_status"].container(border=True).markdown(
        _kpi_html("status", "Status", status),
        unsafe_allow_html=True,
    )
