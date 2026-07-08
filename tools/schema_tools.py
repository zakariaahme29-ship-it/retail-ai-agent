from langchain.tools import tool

from database.connection import db


@tool
def list_tables() -> str:
    """
    List all available tables in the retail database.
    """

    try:
        tables = db.get_usable_table_names()

        return "\n".join(sorted(tables))

    except Exception as e:
        return f"Error listing tables: {str(e)}"
    

from typing import Union

@tool
def get_schema(
    table_names: Union[str, list[str]]
) -> str:
    """
    Return the schema for one or more database tables.
    """

    if isinstance(table_names, str):
        table_names = [table_names]

    if not table_names:
        return "No table names were provided."

    try:
        schema = db.get_table_info(table_names)

        if not schema.strip():
            return "No schema information found."

        return schema

    except Exception as e:
        return f"Schema Error: {str(e)}"   