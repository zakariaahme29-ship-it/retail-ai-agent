import streamlit as st
from datetime import datetime


class TimelineUI:
    """
    Timeline of the current conversation's execution path.
    """

    @staticmethod
    def add(step: str):
        """
        Add a new timeline step.
        """

        if "timeline" not in st.session_state:
            st.session_state.timeline = []

        st.session_state.timeline.append(
            {
                "time": datetime.now().strftime("%H:%M:%S"),
                "step": step,
            }
        )

    @staticmethod
    def clear():
        """
        Clear timeline.
        """

        st.session_state.timeline = []

    @staticmethod
    def render():

        with st.container(border=True):

            if (
                "timeline" not in st.session_state
                or len(st.session_state.timeline) == 0
            ):
                st.caption("No activity yet.")
                return

            events = st.session_state.timeline[-12:]

            rows_html = ""

            for i, event in enumerate(events):

                is_last = i == len(events) - 1

                connector = (
                    "" if is_last
                    else '<div class="rai-timeline-connector"></div>'
                )

                rows_html += f"""
<div class="rai-timeline-item">
    <div class="rai-timeline-line">
        <div class="rai-timeline-dot"></div>
        {connector}
    </div>
    <div>
        <div class="rai-timeline-step">{event['step']}</div>
        <div class="rai-timeline-time">{event['time']}</div>
    </div>
</div>
"""

            st.markdown(rows_html, unsafe_allow_html=True)
