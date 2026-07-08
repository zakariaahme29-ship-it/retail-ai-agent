"""
Direct, read-only SQL queries that power the Live Insights panel.

These are intentionally NOT routed through an LLM agent — they are
dashboard widgets that need to be fast and deterministic on every
page load, not conversational answers. They query the real Northwind
database directly, so the numbers shown are always the current data,
never hardcoded.
"""

from database.connection import get_connection


def get_top_suppliers(limit: int = 5) -> list[dict]:
    """
    Top suppliers ranked by total sales value
    (unit price * quantity * (1 - discount), across all order lines).
    """

    query = """
        SELECT
            s.CompanyName AS supplier,
            SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)) AS total_sales
        FROM OrderDetails od
        JOIN Products p ON p.ProductID = od.ProductID
        JOIN Suppliers s ON s.SupplierID = p.SupplierID
        GROUP BY s.SupplierID
        ORDER BY total_sales DESC
        LIMIT ?
    """

    with get_connection() as conn:
        rows = conn.execute(query, (limit,)).fetchall()

    return [
        {"supplier": row[0], "total_sales": round(row[1] or 0, 2)}
        for row in rows
    ]


def get_sales_overview() -> dict:
    """
    Total sales value, plus a monthly trend for sparkline charting
    and the percentage change between the two most recent months
    that have data.
    """

    total_query = """
        SELECT SUM(UnitPrice * Quantity * (1 - Discount))
        FROM OrderDetails
    """

    trend_query = """
        SELECT
            strftime('%Y-%m', o.OrderDate) AS month,
            SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)) AS total
        FROM OrderDetails od
        JOIN Orders o ON o.OrderID = od.OrderID
        WHERE o.OrderDate IS NOT NULL
        GROUP BY month
        ORDER BY month ASC
    """

    with get_connection() as conn:

        total_row = conn.execute(total_query).fetchone()
        trend_rows = conn.execute(trend_query).fetchall()

    total_sales = round(total_row[0] or 0, 2)

    trend = [
        {"month": row[0], "total": round(row[1] or 0, 2)}
        for row in trend_rows
    ]

    change_pct = None

    if len(trend) >= 2:

        previous = trend[-2]["total"]
        latest = trend[-1]["total"]

        if previous:
            change_pct = round(((latest - previous) / previous) * 100, 1)

    return {
        "total_sales": total_sales,
        "trend": trend,
        "change_pct": change_pct,
    }


def get_inventory_snapshot() -> dict:
    """
    Active product count, low-stock count (at/under reorder level),
    and distinct active category count.
    """

    active_products_query = """
        SELECT COUNT(*) FROM Products WHERE Discontinued = 0
    """

    low_stock_query = """
        SELECT COUNT(*)
        FROM Products
        WHERE Discontinued = 0
          AND UnitsInStock <= ReorderLevel
    """

    categories_query = """
        SELECT COUNT(DISTINCT c.CategoryID)
        FROM Categories c
        JOIN Products p ON p.CategoryID = c.CategoryID
        WHERE p.Discontinued = 0
    """

    with get_connection() as conn:

        active_products = conn.execute(active_products_query).fetchone()[0]
        low_stock = conn.execute(low_stock_query).fetchone()[0]
        categories = conn.execute(categories_query).fetchone()[0]

    return {
        "active_products": active_products,
        "low_stock": low_stock,
        "categories": categories,
    }
