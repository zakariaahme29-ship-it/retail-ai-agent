import json
import streamlit as st

from services.hitl import RetailHITL
from ui.activity import ActivityUI
from ui.timeline import TimelineUI


class HITLModal:

    @staticmethod
    def render():

        if st.session_state.pending_hitl is None:
            return

        interrupt = st.session_state.pending_hitl

        action = interrupt.value["action_requests"][0]

        tool_name = action["name"]
        tool_args = action["args"]
        description = action["description"]

        @st.dialog("Human Approval Required", width="large")
        def approval_dialog():

            st.warning(description)

            st.divider()

            st.subheader("Tool")

            st.code(tool_name)

            st.subheader("Arguments")

            st.json(tool_args)

            st.divider()

            tab1, tab2, tab3, tab4 = st.tabs(
                [
                    "Approve",
                    "Reject",
                    "Edit",
                    "Respond",
                ]
            )

            # -------------------------------------------------
            # APPROVE
            # -------------------------------------------------

            with tab1:

                st.write(
                    "Approve execution without changes."
                )

                if st.button(
                    "Approve",
                    use_container_width=True,
                    type="primary",
                ):

                    response = RetailHITL.approve()

                    ActivityUI.add(
                        "HITL",
                        "Approved action."
                    )

                    TimelineUI.add(
                        "Action Approved"
                    )

                    st.session_state.pending_hitl = None

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response["messages"][-1].content,
                        }
                    )

                    st.rerun()

            # -------------------------------------------------
            # REJECT
            # -------------------------------------------------

            with tab2:

                reason = st.text_area(
                    "Reason",
                    placeholder="Explain why this request is rejected..."
                )

                if st.button(
                    "Reject",
                    use_container_width=True,
                ):

                    response = RetailHITL.reject(reason)

                    ActivityUI.add(
                        "HITL",
                        "Rejected action."
                    )

                    TimelineUI.add(
                        "Action Rejected"
                    )

                    st.session_state.pending_hitl = None

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response["messages"][-1].content,
                        }
                    )

                    st.rerun()

            # -------------------------------------------------
            # EDIT
            # -------------------------------------------------

            with tab3:

                edited = st.text_area(
                    "Edited Arguments (JSON)",
                    value=json.dumps(
                        tool_args,
                        indent=4,
                    ),
                    height=250,
                )

                if st.button(
                    "Execute Edited Action",
                    use_container_width=True,
                ):

                    args = json.loads(edited)

                    response = RetailHITL.edit(
                        tool_name=tool_name,
                        args=args,
                    )

                    ActivityUI.add(
                        "HITL",
                        "Edited action."
                    )

                    TimelineUI.add(
                        "Action Edited"
                    )

                    st.session_state.pending_hitl = None

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response["messages"][-1].content,
                        }
                    )

                    st.rerun()

            # -------------------------------------------------
            # RESPOND
            # -------------------------------------------------

            with tab4:

                message = st.text_area(
                    "Response to Agent",
                    placeholder="Example: Ask the user why the price should be changed."
                )

                if st.button(
                    "Send",
                    use_container_width=True,
                ):

                    response = RetailHITL.respond(message)

                    ActivityUI.add(
                        "HITL",
                        "Responded to agent."
                    )

                    TimelineUI.add(
                        "Agent Response"
                    )

                    st.session_state.pending_hitl = None

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response["messages"][-1].content,
                        }
                    )

                    st.rerun()

        approval_dialog()