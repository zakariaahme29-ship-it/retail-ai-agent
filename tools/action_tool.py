from typing import Annotated

from langchain.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.runnables import RunnableConfig

from langgraph.types import interrupt
from langgraph.prebuilt import InjectedState

from agents.action_agent import action_agent
from prompts.action_prompt import ACTION_PROMPT

from tools.action_tools import (
    update_product_price,
    update_product_stock,
    discontinue_product,
    insert_product,
    delete_product,
)


WRITE_TOOLS_BY_NAME = {
    "update_product_price": update_product_price,
    "update_product_stock": update_product_stock,
    "discontinue_product": discontinue_product,
    "insert_product": insert_product,
    "delete_product": delete_product,
}

# How many prior turns to give the planner as context. This is a safety
# net: the Supervisor is instructed to merge context into a single
# self-contained question, but LLMs don't follow instructions perfectly
# 100% of the time. Giving the planner real history means a slip in the
# Supervisor's merging doesn't turn into a repeated "which product?" loop.
HISTORY_WINDOW = 6


def _recent_history_as_text(messages: list) -> str:
    """
    Turn the last few turns of the Supervisor's conversation into a
    short, readable transcript for the planner — just enough context
    to resolve "chai" into "update chai's price to 30" if the
    Supervisor's own merging didn't catch it.
    """

    recent = messages[-HISTORY_WINDOW:]
    lines = []

    for m in recent:
        if isinstance(m, HumanMessage) and m.content:
            lines.append(f"User: {m.content}")
        elif isinstance(m, AIMessage) and m.content:
            lines.append(f"Assistant: {m.content}")

    return "\n".join(lines)


@tool
def action_tool(
    question: str,
    config: RunnableConfig,
    messages: Annotated[list, InjectedState("messages")],
) -> str:
    """
    Use this tool for database modification requests.

    Responsibilities include:
    - Updating product prices
    - Updating stock quantities
    - Inserting new products
    - Deleting products
    - Discontinuing products

    Use this tool ONLY when the user wants to modify data.

    Do NOT use this tool for:
    - Inventory analysis
    - Sales analysis
    - Business reports
    """

    history_text = _recent_history_as_text(messages)

    planner_input = [SystemMessage(content=ACTION_PROMPT)]

    if history_text:
        planner_input.append(
            HumanMessage(
                content=(
                    "Recent conversation for context (most recent last):\n"
                    f"{history_text}\n\n"
                    f"Latest request to act on: {question}"
                )
            )
        )
    else:
        planner_input.append(HumanMessage(content=question))

    # Step 1 — ask the Action Agent what it would do, without doing it.
    decision = action_agent.invoke(planner_input, config=config)

    if not decision.tool_calls:
        # ACTION_PROMPT tells the model to always explain itself here —
        # either by asking for missing details or by pointing the user
        # elsewhere. This default only fires if it returned nothing at
        # all, which shouldn't normally happen.
        return (
            decision.content
            or "I can help with adding, updating, or removing a product "
               "— what would you like to do, and with which product?"
        )

    call = decision.tool_calls[0]

    # Step 2 — pause here and wait for a human decision. Because this
    # function is running inside the SUPERVISOR's own ToolNode, this
    # `interrupt()` call pauses the Supervisor's graph — the one the
    # API layer checks for `"__interrupt__"` on every /api/chat call.
    approval = interrupt(
        {
            "type": "action_approval",
            "tool": call["name"],
            "arguments": call["args"],
            "description": (
                f"The Action Agent wants to run '{call['name']}' with "
                f"{call['args']}. Approve, edit, or reject this change."
            ),
        }
    )

    decision_value = (approval or {}).get("decision", "reject")

    if decision_value == "reject":
        return "Action cancelled — no changes were made."

    # Step 3 — a human said yes (optionally with edited arguments).
    # Execute the real write tool directly. This is a plain function
    # call, not a nested agent/graph, so there's no interrupt-inside-
    # interrupt problem here.
    final_args = approval.get("edited_arguments") or call["args"]

    write_tool = WRITE_TOOLS_BY_NAME.get(call["name"])

    if write_tool is None:
        return f"Unknown action tool '{call['name']}'."

    return write_tool.invoke(final_args)
