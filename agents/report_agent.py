from config import *
from langchain.agents import create_agent
from prompts.report_prompt import REPORT_PROMPT
from tools.sql_tools import sql_query
from tools.schema_tools import (
    list_tables,
    get_schema,
)
from context.context import RetailContext
from state.state import RetailState
from langgraph.checkpoint.memory import InMemorySaver

report_agent = create_agent(
    model="gpt-5-nano",

    tools=[
        sql_query,
        list_tables,
        get_schema,
    ],

    system_prompt=REPORT_PROMPT,

    context_schema=RetailContext,
    state_schema=RetailState,

    checkpointer=InMemorySaver(),
)