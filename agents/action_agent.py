from config import *  # noqa: F401,F403

from langchain.chat_models import init_chat_model

from tools.action_tools import (
    update_product_price,
    update_product_stock,
    discontinue_product,
    insert_product,
    delete_product,
)

# --------------------------------------------------------------------
# Why this isn't a create_agent(...) graph with its own checkpointer
# anymore:
#
# It used to be. But that meant its HumanInTheLoopMiddleware interrupt
# was raised inside a graph invoked *synchronously and nested* from
# inside the Supervisor's own tool call. That inner interrupt never
# reached the Supervisor, the API layer, or the UI — there was no way
# for anything outside to know an approval was pending.
#
# The Action Agent is now a lightweight "planner": one LLM call, bound
# to the write tools, that decides WHICH tool to use and WHAT
# arguments to pass — without executing anything. It does not run as
# its own graph and has no checkpointer of its own.
#
# tools/action_tool.py (the Supervisor-facing wrapper) takes that
# proposal and calls `interrupt()` itself, from inside the
# SUPERVISOR's own ToolNode — which pauses the Supervisor's graph,
# the one the API layer actually observes. Only after a human
# approves does it execute the real write tool.
# --------------------------------------------------------------------

WRITE_TOOLS = [
    update_product_price,
    update_product_stock,
    discontinue_product,
    insert_product,
    delete_product,
]

action_agent = init_chat_model("gpt-5-nano").bind_tools(WRITE_TOOLS)
