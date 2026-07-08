from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig

from agents.inventory_agent import inventory_agent


@tool
def inventory_tool(question: str, config: RunnableConfig) -> str:
    """
    Use this tool for inventory-related questions.

    Responsibilities include:
    - Stock availability
    - Inventory levels
    - Low-stock products
    - Out-of-stock products
    - Reorder analysis
    - Product information
    - Supplier information
    - Category information

    Do NOT use this tool for:
    - Sales analysis
    - Business reports
    - Database modifications
    """

    response = inventory_agent.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
    )

    return response["messages"][-1].content