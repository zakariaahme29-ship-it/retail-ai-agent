import streamlit as st


def build_layout():
    """
    Build the main dashboard layout.

    Returns:
        Dictionary containing all placeholders.
    """

    placeholders = {}

    # ===========================
    # Header
    # ===========================

    st.markdown(
        """
<div class="rai-eyebrow">Multi-Agent Retail Platform</div>
<h1 class="rai-title">Retail AI Assistant</h1>
<div class="rai-subtitle">
    Ask about inventory, sales, or reports — routed automatically
    to the right agent.
</div>
""",
        unsafe_allow_html=True,
    )

    st.write("")

    # ===========================
    # KPI Cards
    # ===========================

    card1, card2, card3, card4 = st.columns(4)

    placeholders["card_requests"] = card1.empty()
    placeholders["card_agent"] = card2.empty()
    placeholders["card_memory"] = card3.empty()
    placeholders["card_status"] = card4.empty()

    st.divider()

    # ===========================
    # Main Area
    # ===========================

    left, right = st.columns([2.2, 1])

    with left:

        st.subheader("Conversation")

        placeholders["chat"] = st.container(
            border=False
        )

    with right:

        placeholders["insights"] = st.container(
            border=False
        )

        st.write("")

        st.subheader("Agent Status")

        placeholders["status"] = st.container(
            border=False
        )

        st.subheader("Execution Timeline")

        placeholders["timeline"] = st.container(
            border=False
        )

    st.divider()

    # ===========================
    # Activity Feed
    # ===========================

    st.subheader("Activity")

    placeholders["activity"] = st.container(
        border=False
    )

    return placeholders