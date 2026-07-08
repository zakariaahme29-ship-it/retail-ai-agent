from langchain_community.utilities import SQLDatabase
import sqlite3

DATABASE_PATH = "database/northwind2000-simplified.sqlite"

db = SQLDatabase.from_uri(f"sqlite:///{DATABASE_PATH}")


def get_connection():
    return sqlite3.connect(DATABASE_PATH)