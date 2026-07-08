from config import *
from langchain.agents import create_agent
from prompts.supervisor_prompt import SUPERVISOR_PROMPT
from tools.inventory_tool import inventory_tool
from tools.sales_tool import sales_tool
from tools.report_tool import report_tool
from tools.action_tool import action_tool
from langgraph.checkpoint.memory import InMemorySaver
from context.context import RetailContext
from state.state import RetailState

supervisor_agent = create_agent(
    model="gpt-5-nano",

    tools=[
        inventory_tool,
        sales_tool,
        report_tool,
        action_tool,
    ],

    system_prompt=SUPERVISOR_PROMPT,

    context_schema=RetailContext,
    state_schema=RetailState,

    checkpointer=InMemorySaver(),
)