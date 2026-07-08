from config import *
from langchain.agents import create_agent
from prompts.inventory_prompt import INVENTORY_PROMPT
from tools.sql_tools import sql_query
from tools.schema_tools import (
    list_tables,
    get_schema,
)
from langgraph.checkpoint.memory import InMemorySaver
from context.context import RetailContext
from state.state import RetailState

inventory_agent = create_agent(
    model="gpt-5-nano",

    tools=[
        sql_query,
        list_tables,
        get_schema,
    ],

    system_prompt=INVENTORY_PROMPT,

    context_schema=RetailContext,
    state_schema=RetailState,

    checkpointer=InMemorySaver(),
)