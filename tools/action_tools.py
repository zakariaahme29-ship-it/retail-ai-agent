from langchain.tools import tool

from database.helpers import execute_write_query


@tool
def update_product_price(
    product_name: str,
    new_price: float,
) -> str:
    """
    Update the unit price of a product.
    """

    try:
        rows = execute_write_query(
            """
            UPDATE Products
            SET UnitPrice = ?
            WHERE ProductName = ? COLLATE NOCASE
            """,
            (new_price, product_name),
        )

        if rows == 0:
            return f"Product '{product_name}' not found."

        return f"Price of '{product_name}' updated to {new_price:.2f}."

    except Exception as e:
        return f"Database Error: {e}"
    

@tool
def update_product_stock(
    product_name: str,
    units_in_stock: int,
) -> str:
    """
    Update the stock quantity of a product.
    """

    try:
        rows = execute_write_query(
            """
            UPDATE Products
            SET UnitsInStock = ?
            WHERE ProductName = ? COLLATE NOCASE
            """,
            (units_in_stock, product_name),
        )

        if rows == 0:
            return f"Product '{product_name}' not found."

        return (
            f"Stock of '{product_name}' updated to "
            f"{units_in_stock} units."
        )

    except Exception as e:
        return f"Database Error: {e}"


@tool
def discontinue_product(product_name: str) -> str:
    """
    Mark a product as discontinued.

    Args:
        product_name: Name of the product.

    Returns:
        Success or error message.
    """

    try:
        rows = execute_write_query(
            """
            UPDATE Products
            SET Discontinued = 1
            WHERE ProductName = ? COLLATE NOCASE
            """,
            (product_name,),
        )

        if rows == 0:
            return f"Product '{product_name}' not found."

        return f"Product '{product_name}' has been marked as discontinued."

    except Exception as e:
        return f"Database Error: {e}"    



@tool
def insert_product(
    product_name: str,
    supplier_id: int,
    category_id: int,
    quantity_per_unit: str,
    unit_price: float,
    units_in_stock: int = 0,
    units_on_order: int = 0,
    reorder_level: int = 0,
) -> str:
    """
    Insert a new product into the database.
    """

    try:
        execute_write_query(
            """
            INSERT INTO Products (
                ProductName,
                SupplierID,
                CategoryID,
                QuantityPerUnit,
                UnitPrice,
                UnitsInStock,
                UnitsOnOrder,
                ReorderLevel,
                Discontinued
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)
            """,
            (
                product_name,
                supplier_id,
                category_id,
                quantity_per_unit,
                unit_price,
                units_in_stock,
                units_on_order,
                reorder_level,
            ),
        )

        return f"Product '{product_name}' was successfully added."

    except Exception as e:
        return f"Database Error: {e}"
    

@tool
def delete_product(
    product_name: str,
) -> str:
    """
    Delete a product from the database.
    """

    try:
        rows = execute_write_query(
            """
            DELETE FROM Products
            WHERE ProductName = ? COLLATE NOCASE
            """,
            (product_name,),
        )

        if rows == 0:
            return f"Product '{product_name}' not found."

        return f"Product '{product_name}' was successfully deleted."

    except Exception as e:
        return f"Database Error: {e}"    