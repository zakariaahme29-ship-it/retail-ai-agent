import streamlit as st

from langchain_core.messages import AIMessage, ToolMessage

from services.retail_agent import RetailService
from ui.activity import ActivityUI
from ui.timeline import TimelineUI


TOOL_LABELS = {
    "inventory_tool": "Inventory",
    "sales_tool": "Sales",
    "report_tool": "Report",
    "action_tool": "Action",
}


class ChatUI:

    @staticmethod
    def render_history():
        """
        Render previous conversation.
        """

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    @staticmethod
    def _trace_response(response: dict):
        """
        Walk the Supervisor's message trajectory and turn it into
        Activity Feed + Timeline entries, so the dashboard reflects
        what actually happened during this turn.
        """

        for message in response.get("messages", []):

            if isinstance(message, AIMessage) and message.tool_calls:

                for call in message.tool_calls:

                    agent_label = TOOL_LABELS.get(
                        call["name"], call["name"]
                    )

                    ActivityUI.add(
                        "Supervisor",
                        f"Routing request to {agent_label} Agent",
                    )

                    TimelineUI.add(f"Supervisor → {agent_label}")

                    st.session_state.current_agent = agent_label

            elif isinstance(message, ToolMessage):

                agent_label = TOOL_LABELS.get(
                    message.name, message.name
                )

                ActivityUI.add(
                    agent_label,
                    "Returned a result",
                )

                TimelineUI.add(f"{agent_label} → Completed")

    @staticmethod
    def render_input():
        """
        Render chat input and process requests.
        """

        prompt = st.chat_input(
            "Ask anything about your retail business..."
        )

        if not prompt:
            return

        # -------------------------
        # User Message
        # -------------------------

        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        st.session_state.request_count += 1

        with st.chat_message("user"):
            st.markdown(prompt)

        # -------------------------
        # Assistant
        # -------------------------

        with st.chat_message("assistant"):

            thinking = st.empty()

            thinking.markdown("Thinking...")

            TimelineUI.add("Request received")

            ActivityUI.add(
                "Supervisor",
                "Received request",
            )

            st.session_state.status = "Running"
            st.session_state.current_agent = "Supervisor"

            try:
                response = RetailService.invoke(
                    prompt,
                    thread_id=st.session_state.thread_id,
                    client_name=st.session_state.client_name,
                    company_name=st.session_state.company_name,
                    user_role=st.session_state.user_role,
                )

            except Exception as e:

                thinking.empty()

                error_text = (
                    "Something went wrong while processing that "
                    f"request: {e}"
                )

                st.error(error_text)

                ActivityUI.add("Supervisor", "Error while processing")
                st.session_state.status = "Error"

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": error_text,
                    }
                )

                return

            thinking.empty()

            # -------------------------
            # HITL
            # -------------------------

            if "__interrupt__" in response:

                st.session_state.pending_hitl = response["__interrupt__"][0]

                text = (
                    "Approval required before I can continue."
                )

                st.markdown(text)

                ActivityUI.add("Action", "Waiting for approval")
                TimelineUI.add("Action → Waiting Approval")

                st.session_state.status = "Waiting for approval"

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": text,
                    }
                )

                return

            # -------------------------
            # Trace + Normal Response
            # -------------------------

            ChatUI._trace_response(response)

            answer = response["messages"][-1].content

            st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                }
            )

            st.session_state.status = "Completed"

    @staticmethod
    def render():

        ChatUI.render_history()

        ChatUI.render_input()
