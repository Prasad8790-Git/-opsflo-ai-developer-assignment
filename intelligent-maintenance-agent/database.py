"""SQLite persistence layer."""
import os
import sqlite3
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

load_dotenv()
DEFAULT_DB = Path(__file__).parent / "database" / "maintenance.db"
DB_PATH = Path(os.getenv("DATABASE_PATH", str(DEFAULT_DB)))


def get_connection() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL CHECK(category IN ('Electrical','Mechanical','Sensor','Unknown')),
                priority TEXT NOT NULL CHECK(priority IN ('Low','Medium','High')),
                explanation TEXT NOT NULL,
                method TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
            )
            """
        )


def insert_complaint(result: Any) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO maintenance_complaints
                (complaint, category, priority, explanation, method)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                result.complaint,
                result.category,
                result.priority,
                result.explanation,
                result.method,
            ),
        )
        return int(cursor.lastrowid)


def get_recent_complaints(limit: int = 10) -> list[dict]:
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM maintenance_complaints ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
        return [dict(row) for row in rows]
