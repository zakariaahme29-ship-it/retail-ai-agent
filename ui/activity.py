import streamlit as st
from datetime import datetime


AGENT_COLORS = {
    "Supervisor": "#6366f1",
    "Inventory": "#0d9488",
    "Sales": "#d97706",
    "Report": "#e11d48",
    "Action": "#dc2626",
    "HITL": "#d97706",
}


class ActivityUI:
    """
    Renders the activity feed shown on the dashboard.
    """

    @staticmethod
    def add(agent: str, message: str):
        """
        Add a new activity event.
        """

        if "activity" not in st.session_state:
            st.session_state.activity = []

        st.session_state.activity.append(
            {
                "time": datetime.now().strftime("%H:%M:%S"),
                "agent": agent,
                "message": message,
            }
        )

    @staticmethod
    def clear():
        """
        Clear activity history.
        """

        st.session_state.activity = []

    @staticmethod
    def render():

        with st.container(border=True):

            if (
                "activity" not in st.session_state
                or len(st.session_state.activity) == 0
            ):
                st.caption("No activity yet — ask a question to get started.")
                return

            rows_html = ""

            for event in reversed(st.session_state.activity[-30:]):

                color = AGENT_COLORS.get(event["agent"], "#9aa1ac")

                rows_html += f"""
<div class="rai-activity-item">
    <span class="rai-activity-dot" style="background:{color};"></span>
    <div>
        <div class="rai-activity-agent">{event['agent']}</div>
        <div class="rai-activity-msg">{event['message']}</div>
    </div>
    <span class="rai-activity-time">{event['time']}</span>
</div>
"""

            st.markdown(rows_html, unsafe_allow_html=True)
