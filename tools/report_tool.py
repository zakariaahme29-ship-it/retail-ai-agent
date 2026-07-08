from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig

from agents.report_agent import report_agent


@tool
def report_tool(question: str, config: RunnableConfig) -> str:
    """
    Use this tool to generate business reports.

    Responsibilities include:
    - Executive summaries
    - Business reports
    - KPI reports
    - Monthly reports
    - Quarterly reports
    - Annual reports

    This tool may combine inventory and sales information
    into a single business report.

    Do NOT use this tool for:
    - Database modifications
    """

    response = report_agent.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config,
    )

    return response["messages"][-1].content