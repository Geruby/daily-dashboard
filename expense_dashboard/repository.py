from datetime import date

import pandas as pd

from .database import DEFAULT_DB_PATH, get_connection


def list_categories(db_path=DEFAULT_DB_PATH):
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT id, name FROM categories ORDER BY name").fetchall()
    return [(row["id"], row["name"]) for row in rows]


def add_expense(amount, description, category_id, spent_on, db_path=DEFAULT_DB_PATH):
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "INSERT INTO expenses (amount, description, category_id, spent_on) "
            "VALUES (?, ?, ?, ?)",
            (amount, description.strip(), category_id, spent_on.isoformat()),
        )
        return cursor.lastrowid


def delete_expense(expense_id, db_path=DEFAULT_DB_PATH):
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        return cursor.rowcount > 0


def get_expenses(start: date, end: date, db_path=DEFAULT_DB_PATH) -> pd.DataFrame:
    query = """
        SELECT e.id, e.spent_on, c.name AS category, e.description, e.amount
        FROM expenses e
        JOIN categories c ON c.id = e.category_id
        WHERE e.spent_on BETWEEN ? AND ?
        ORDER BY e.spent_on DESC, e.id DESC
    """
    with get_connection(db_path) as conn:
        df = pd.read_sql_query(
            query, conn, params=(start.isoformat(), end.isoformat())
        )
    df["spent_on"] = pd.to_datetime(df["spent_on"])
    return df
