from database.connection import get_connection


def execute_write_query(
    query: str,
    parameters: tuple,
) -> int:
    """
    Execute an INSERT, UPDATE, or DELETE query.

    Returns:
        Number of affected rows.
    """

    with get_connection() as conn:
        cursor = conn.execute(query, parameters)
        return cursor.rowcount