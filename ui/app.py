import config  # noqa: F401  (loads .env via python-dotenv on import)

import streamlit as st

from ui.theme import Theme
from ui.sidebar import render_sidebar
from ui.layout import build_layout
from ui.cards import render_cards
from ui.chat import ChatUI
from ui.timeline import TimelineUI
from ui.activity import ActivityUI
from ui.status import StatusUI
from ui.insights import InsightsUI
from ui.hitl_modal import HITLModal

from utils.session import init_session


def main():

    # ===========================
    # Setup
    # ===========================

    Theme.setup()

    init_session()

    render_sidebar()

    # ===========================
    # Layout (reserves screen slots;
    # fill order below controls freshness,
    # not visual position)
    # ===========================

    placeholders = build_layout()

    # ===========================
    # Chat first: this is where a new
    # message gets processed and updates
    # session_state (activity, timeline,
    # status, current_agent, request_count)
    # ===========================

    with placeholders["chat"]:
        ChatUI.render()

    # ===========================
    # Human In The Loop
    # (renders a dialog if a request is
    # paused waiting on approval)
    # ===========================

    HITLModal.render()

    # ===========================
    # Everything below reflects the
    # latest session_state after the
    # chat turn above.
    # ===========================

    render_cards(placeholders)

    with placeholders["insights"]:
        InsightsUI.render()

    with placeholders["status"]:
        StatusUI.render()

    with placeholders["timeline"]:
        TimelineUI.render()

    with placeholders["activity"]:
        ActivityUI.render()


if __name__ == "__main__":
    main()
