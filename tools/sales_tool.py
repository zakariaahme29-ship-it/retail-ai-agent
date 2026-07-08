from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig

from agents.sales_agent import sales_agent


@tool
def sales_tool(question: str, config: RunnableConfig) -> str:
    """
    Use this tool for sales and business analytics.

    Responsibilities include:
    - Revenue analysis
    - Profit analysis
    - Customer analysis
    - Order analysis
    - Sales performance
    - Product sales
    - Supplier sales
    - Category sales
    - Sales trends

    Do NOT use this tool for:
    - Inventory analysis
    - Business reports
    - Database modifications
    """
    response = sales_agent.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
    )

    return response["messages"][-1].content