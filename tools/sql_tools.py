from langchain.tools import tool
from database.connection import db


@tool
def sql_query(query: str) -> str:
    """
    Execute a read-only SQL query against the retail database.

    Args:
        query: A valid SQLite SELECT query.

    Returns:
        Query results as a string.
    """

    # Block write operations
    forbidden_keywords = [
        "INSERT",
        "UPDATE",
        "DELETE",
        "DROP",
        "ALTER",
        "CREATE",
        "TRUNCATE",
        "REPLACE",
    ]

    normalized_query = query.upper()

    if any(keyword in normalized_query for keyword in forbidden_keywords):
        return (
            "Error: Write operations are not allowed. "
            "Use the Action Agent for database modifications."
        )

    try:
        result = db.run(query)

        if not result:
            return "No records found."

        return str(result)

    except Exception as e:
        return f"SQL Error: {str(e)}"