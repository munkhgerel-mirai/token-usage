"""SQLite storage layer for token usage records."""

from __future__ import annotations

import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def get_db_path() -> Path:
    """Return the configured database path.

    Uses TOKEN_USAGE_DB environment variable if set; otherwise defaults to
    `.token_usage/usage.db` in the project root.
    """
    env_path = os.environ.get("TOKEN_USAGE_DB")
    if env_path:
        path = Path(env_path)
        if path.is_absolute():
            return path
        # Interpret relative paths as relative to project root
        return path.resolve()

    # Default: .token_usage/usage.db in project root
    return Path(__file__).resolve().parent.parent / ".token_usage" / "usage.db"


def _init_db(conn: sqlite3.Connection) -> None:
    """Initialize the database schema with WAL mode and required indexes."""
    cursor = conn.cursor()

    # Create the table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usage_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            provider TEXT NOT NULL,
            model TEXT NOT NULL,
            workflow TEXT NOT NULL DEFAULT 'default',
            prompt_tokens INTEGER NOT NULL,
            completion_tokens INTEGER NOT NULL,
            total_tokens INTEGER NOT NULL
        )
    """)

    # Create indexes
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_usage_timestamp ON usage_records(timestamp)
    """)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_usage_provider_model ON usage_records(provider, model)
    """)
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_usage_workflow ON usage_records(workflow)
    """)

    # Enable WAL mode for concurrent read/write performance
    cursor.execute("PRAGMA journal_mode = WAL")

    conn.commit()


def get_connection() -> sqlite3.Connection:
    """Return a connection to the SQLite database.

    Creates the database file and initializes schema if it doesn't exist.
    Enables WAL mode for better concurrent access.
    """
    db_path = get_db_path()
    db_path.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(db_path)
    _init_db(conn)
    return conn


def write_record(record: dict[str, Any]) -> bool:
    """Write a usage record to the database.

    Args:
        record: Dictionary containing:
            - provider (str)
            - model (str)
            - workflow (str)
            - prompt_tokens (int)
            - completion_tokens (int)
            - total_tokens (int)

    Returns:
        True if the record was written successfully.

    Raises:
        sqlite3.Error: If the write fails.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            INSERT INTO usage_records (
                timestamp, provider, model, workflow, prompt_tokens, completion_tokens, total_tokens
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                record.get("timestamp", datetime.now(timezone.utc).isoformat()),
                record["provider"],
                record["model"],
                record.get("workflow", "default"),
                record["prompt_tokens"],
                record["completion_tokens"],
                record["total_tokens"],
            ),
        )
        conn.commit()
        return True
    except sqlite3.Error:
        conn.rollback()
        raise
    finally:
        conn.close()


def get_aggregation_by_model(
    start_date: str | None = None,
    end_date: str | None = None,
) -> list[dict[str, Any]]:
    """Aggregate usage by model for a date range.

    Args:
        start_date: ISO 8601 date string (inclusive), defaults to beginning of time.
        end_date: ISO 8601 date string (inclusive), defaults to now.

    Returns:
        List of dicts with model, total_prompt_tokens, total_completion_tokens, total_tokens.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        where_clauses = ["1=1"]
        params: list[str] = []

        if start_date:
            where_clauses.append("timestamp >= ?")
            params.append(start_date)
        if end_date:
            where_clauses.append("timestamp <= ?")
            params.append(end_date)

        query = f"""
            SELECT model,
                   SUM(prompt_tokens) as total_prompt_tokens,
                   SUM(completion_tokens) as total_completion_tokens,
                   SUM(total_tokens) as total_tokens,
                   COUNT(*) as record_count
            FROM usage_records
            WHERE {' AND '.join(where_clauses)}
            GROUP BY model
            ORDER BY total_tokens DESC
        """

        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [
            {
                "model": row[0],
                "total_prompt_tokens": row[1],
                "total_completion_tokens": row[2],
                "total_tokens": row[3],
                "record_count": row[4],
            }
            for row in rows
        ]
    finally:
        conn.close()


def get_aggregation_by_workflow(
    start_date: str | None = None,
    end_date: str | None = None,
) -> list[dict[str, Any]]:
    """Aggregate usage by workflow for a date range.

    Args:
        start_date: ISO 8601 date string (inclusive), defaults to beginning of time.
        end_date: ISO 8601 date string (inclusive), defaults to now.

    Returns:
        List of dicts with workflow, total_tokens, record_count.
    """
    conn = get_connection()
    try:
        cursor = conn.cursor()
        where_clauses = ["1=1"]
        params: list[str] = []

        if start_date:
            where_clauses.append("timestamp >= ?")
            params.append(start_date)
        if end_date:
            where_clauses.append("timestamp <= ?")
            params.append(end_date)

        query = f"""
            SELECT workflow,
                   SUM(total_tokens) as total_tokens,
                   COUNT(*) as record_count
            FROM usage_records
            WHERE {' AND '.join(where_clauses)}
            GROUP BY workflow
            ORDER BY total_tokens DESC
        """

        cursor.execute(query, params)
        rows = cursor.fetchall()
        return [
            {
                "workflow": row[0],
                "total_tokens": row[1],
                "record_count": row[2],
            }
            for row in rows
        ]
    finally:
        conn.close()
