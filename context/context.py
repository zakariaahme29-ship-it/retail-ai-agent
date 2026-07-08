from dataclasses import dataclass


@dataclass
class RetailContext:
    client_name: str = "Northwind"
    company_name: str = "Northwind Traders"
    user_role: str = "Manager"