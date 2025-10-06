"""Configuración de base de datos SQLite."""

import sqlite3
from contextlib import contextmanager
from typing import Generator

DATABASE_URL = "tasks.db"


def init_db() -> None:
    """Inicializa la base de datos creando las tablas necesarias."""
    conn = sqlite3.connect(DATABASE_URL)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed INTEGER NOT NULL DEFAULT 0
        )
    """)

    conn.commit()
    conn.close()


@contextmanager
def get_db() -> Generator[sqlite3.Connection, None, None]:
    """
    Context manager para obtener una conexión a la base de datos.

    Yields:
        sqlite3.Connection: Conexión a la base de datos

    Example:
        >>> with get_db() as conn:
        ...     cursor = conn.cursor()
        ...     cursor.execute("SELECT * FROM tasks")
    """
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row  # Para obtener resultados como diccionarios
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
