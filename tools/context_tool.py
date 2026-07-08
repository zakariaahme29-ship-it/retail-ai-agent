from langchain.tools import tool
from langchain_core.runnables import RunnableConfig

from context.context import RetailContext


@tool
def get_context(config: RunnableConfig) -> str:
    """
    Retrieve the current client context.
    """

    context: RetailContext = config["configurable"].get("retail_context")

    return (
        f"Client Name: {context.client_name}\n"
        f"Company Name: {context.company_name}\n"
        f"User Role: {context.user_role}"
    )