import streamlit as st


BRAND_ICON = """<svg viewBox="0 0 24 24" fill="none" stroke="white"
    stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/>
    <path d="M3 6h18"/>
    <path d="M16 10a4 4 0 0 1-8 0"/>
</svg>"""


def render_sidebar():
    """
    Render the application sidebar.
    """

    with st.sidebar:

        st.markdown(
            f"""
<div class="rai-brand">
    <div class="rai-brand-badge">{BRAND_ICON}</div>
    <div class="rai-brand-name">Retail AI</div>
</div>
""",
            unsafe_allow_html=True,
        )

        st.divider()

        st.markdown('<p class="rai-label">Client</p>', unsafe_allow_html=True)

        st.markdown(
            f"""
<p class="rai-field"><b>Name</b> — {st.session_state.client_name}</p>
<p class="rai-field"><b>Company</b> — {st.session_state.company_name}</p>
<p class="rai-field"><b>Role</b> — {st.session_state.user_role}</p>
""",
            unsafe_allow_html=True,
        )

        st.divider()

        st.markdown(
            '<p class="rai-label">Conversation</p>',
            unsafe_allow_html=True,
        )

        st.code(st.session_state.thread_id, language=None)

        st.markdown(
            f'<p class="rai-field">Requests — <b>{st.session_state.request_count}</b></p>',
            unsafe_allow_html=True,
        )

        st.divider()

        st.markdown(
            '<p class="rai-label">Current Status</p>',
            unsafe_allow_html=True,
        )

        st.markdown(
            f"""
<p class="rai-field"><b>{st.session_state.status}</b></p>
<p class="rai-field">Agent — <b>{st.session_state.current_agent}</b></p>
""",
            unsafe_allow_html=True,
        )

        st.divider()

        if st.button(
            "Clear Conversation",
            use_container_width=True,
        ):

            st.session_state.messages = []
            st.session_state.timeline = []
            st.session_state.activity = []
            st.session_state.request_count = 0
            st.session_state.status = "Ready"
            st.session_state.current_agent = "Supervisor"

            st.rerun()
