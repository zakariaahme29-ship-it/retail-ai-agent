from agents.supervisor import supervisor_agent

from context.context import RetailContext

from langchain.messages import HumanMessage
from langgraph.types import Command


class RetailService:
    """
    Service layer between a UI (Streamlit, FastAPI, or anything
    else) and the LangGraph agent. Framework-agnostic: callers pass
    in thread_id and context explicitly rather than this class
    reaching into a specific UI framework's global state.
    """

    agent = supervisor_agent

    # --------------------------------------------------
    # Context
    # --------------------------------------------------

    @staticmethod
    def get_context(
        client_name: str = "Northwind",
        company_name: str = "Northwind Traders",
        user_role: str = "Manager",
    ):

        return RetailContext(
            client_name=client_name,
            company_name=company_name,
            user_role=user_role,
        )

    # --------------------------------------------------
    # Config
    # --------------------------------------------------

    @staticmethod
    def get_config(
        thread_id: str,
        client_name: str = "Northwind",
        company_name: str = "Northwind Traders",
        user_role: str = "Manager",
    ):

        return {
            "configurable": {
                "thread_id": thread_id,
                "retail_context": RetailService.get_context(
                    client_name, company_name, user_role
                ),
            }
        }

    # --------------------------------------------------
    # Invoke
    # --------------------------------------------------

    @staticmethod
    def invoke(question: str, thread_id: str, **context_kwargs):

        return RetailService.agent.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=RetailService.get_config(thread_id, **context_kwargs),
        )

    # --------------------------------------------------
    # Stream
    # --------------------------------------------------

    @staticmethod
    def stream(question: str, thread_id: str, **context_kwargs):

        return RetailService.agent.stream(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=RetailService.get_config(thread_id, **context_kwargs),
            stream_mode="updates",
        )

    # --------------------------------------------------
    # Resume HITL
    # --------------------------------------------------

    @staticmethod
    def resume(
        decision: str,
        thread_id: str,
        edited_arguments: dict | None = None,
        **context_kwargs,
    ):

        return RetailService.agent.invoke(
            Command(
                resume={
                    "decision": decision,
                    "edited_arguments": edited_arguments,
                }
            ),
            config=RetailService.get_config(thread_id, **context_kwargs),
        )
