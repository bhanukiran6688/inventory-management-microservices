import sqlite3
from contextlib import contextmanager
from typing import Iterator

from common.config import settings


class DatabaseManager:
    """Handles SQLite connection lifecycle for the product service."""

    @staticmethod
    @contextmanager
    def get_connection() -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(settings.DATABASE_PATH)
        connection.row_factory = sqlite3.Row
        try:
            yield connection
        finally:
            connection.close()

    @staticmethod
    def initialize_database() -> None:
        """Creates the products table if it does not exist."""
        with DatabaseManager.get_connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS products (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    price REAL NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.commit()
