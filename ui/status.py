import streamlit as st


AGENT_COLORS = {
    "Supervisor": "#6366f1",
    "Inventory": "#0d9488",
    "Sales": "#d97706",
    "Report": "#e11d48",
    "Action": "#dc2626",
}

AGENTS = ["Supervisor", "Inventory", "Sales", "Report"]

BADGE_STYLES = {
    "Idle": ("#9aa1ac", "#f1f2f5"),
    "Running": ("#6366f1", "#eeeeff"),
    "Completed": ("#16a34a", "#e9f9ee"),
    "Waiting for approval": ("#d97706", "#fef3e2"),
    "Error": ("#dc2626", "#fdeaea"),
}


class StatusUI:
    """
    Renders a live status chip for every agent in the system.
    """

    @staticmethod
    def render():

        with st.container(border=True):

            active_agent = st.session_state.current_agent
            active_state = st.session_state.status

            rows_html = ""

            for agent in AGENTS:

                is_active = agent == active_agent

                label = active_state if is_active else "Idle"

                if label not in BADGE_STYLES:
                    label = "Idle"

                badge_color, badge_bg = BADGE_STYLES[label]

                dot_color = AGENT_COLORS.get(agent, "#9aa1ac")

                pulse_class = (
                    "pulse" if (is_active and label == "Running") else ""
                )

                rows_html += f"""
<div class="rai-agent-row">
    <div class="rai-agent-name">
        <span class="rai-agent-dot {pulse_class}"
              style="background:{dot_color}; color:{dot_color};"></span>
        {agent}
    </div>
    <span class="rai-badge"
          style="color:{badge_color}; background:{badge_bg};">{label}</span>
</div>
"""

            st.markdown(rows_html, unsafe_allow_html=True)
