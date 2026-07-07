"""Unit and integration tests for the storage layer."""

import os
import sqlite3
from pathlib import Path

import pytest

from src.storage import (
    get_aggregation_by_model,
    get_aggregation_by_workflow,
    get_connection,
    write_record,
)


@pytest.fixture(autouse=True)
def setup_env_for_tests(tmp_path, monkeypatch) -> None:
    """Set a test-specific DB path for all storage tests to avoid polluting project root."""
    test_db = tmp_path / "test_usage.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(test_db))


def test_get_db_path_uses_env_var(tmp_path, monkeypatch) -> None:
    """get_db_path returns the path from TOKEN_USAGE_DB env var."""
    custom_path = tmp_path / "custom" / "db.sqlite"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(custom_path))

    from src.storage import get_db_path
    assert get_db_path() == custom_path.resolve()


def test_get_connection_creates_db_and_schema(tmp_path, monkeypatch) -> None:
    """get_connection creates database file and initializes schema."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    conn = get_connection()

    assert db_path.exists()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='usage_records'")
    assert cursor.fetchone() is not None

    # Check WAL mode is enabled
    cursor.execute("PRAGMA journal_mode")
    assert cursor.fetchone()[0] == "wal"

    conn.close()


def test_get_connection_creates_indexes(tmp_path, monkeypatch) -> None:
    """get_connection creates required indexes."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='index' AND name='idx_usage_timestamp'"
    )
    assert cursor.fetchone() is not None

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='index' AND name='idx_usage_provider_model'"
    )
    assert cursor.fetchone() is not None

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='index' AND name='idx_usage_workflow'"
    )
    assert cursor.fetchone() is not None

    conn.close()


def test_write_record_success(tmp_path, monkeypatch) -> None:
    """write_record inserts a record successfully."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    record = {
        "provider": "openai",
        "model": "gpt-4o",
        "workflow": "code-review",
        "prompt_tokens": 100,
        "completion_tokens": 40,
        "total_tokens": 140,
    }

    result = write_record(record)

    assert result is True

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usage_records")
    rows = cursor.fetchall()

    assert len(rows) == 1
    # Columns: id, timestamp, provider, model, workflow, prompt_tokens, completion_tokens, total_tokens
    assert rows[0][2] == "openai"  # provider is column 2 (0-indexed)
    assert rows[0][3] == "gpt-4o"  # model is column 3
    assert rows[0][4] == "code-review"  # workflow is column 4
    assert rows[0][5] == 100  # prompt_tokens is column 5
    assert rows[0][6] == 40  # completion_tokens is column 6
    assert rows[0][7] == 140  # total_tokens is column 7

    conn.close()


def test_write_record_default_workflow(tmp_path, monkeypatch) -> None:
    """write_record uses 'default' workflow when not provided."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    record = {
        "provider": "openai",
        "model": "gpt-4o",
        "prompt_tokens": 50,
        "completion_tokens": 25,
        "total_tokens": 75,
    }

    write_record(record)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT workflow FROM usage_records")
    assert cursor.fetchone()[0] == "default"

    conn.close()


def test_write_record_timestamp_defaulted(tmp_path, monkeypatch) -> None:
    """write_record defaults timestamp when not provided."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    record = {
        "provider": "openai",
        "model": "gpt-4o",
        "prompt_tokens": 50,
        "completion_tokens": 25,
        "total_tokens": 75,
    }

    write_record(record)

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT timestamp FROM usage_records")
    timestamp = cursor.fetchone()[0]

    # Timestamp should be an ISO 8601 string
    assert "T" in timestamp
    assert timestamp.endswith("Z") or "+" in timestamp

    conn.close()


def test_write_record_reverts_on_error(tmp_path, monkeypatch) -> None:
    """write_record rolls back on error and does not commit partial data."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    record = {
        "provider": "openai",
        "model": "gpt-4o",
        "prompt_tokens": 50,
        "completion_tokens": 25,
        "total_tokens": 75,
    }

    # Write first record
    write_record(record)

    # Try to write a record with invalid data type (will fail on integer cast)
    bad_record = {**record, "model": None}

    with pytest.raises(Exception):
        write_record(bad_record)

    # Only the first record should exist
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM usage_records")
    assert cursor.fetchone()[0] == 1
    conn.close()


def test_aggregation_by_model(tmp_path, monkeypatch) -> None:
    """get_aggregation_by_model returns correct aggregation."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    # Insert test records
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "A",
        "prompt_tokens": 100, "completion_tokens": 40, "total_tokens": 140,
    })
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "B",
        "prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70,
    })
    write_record({
        "provider": "anthropic", "model": "claude-3-5-sonnet", "workflow": "A",
        "prompt_tokens": 80, "completion_tokens": 30, "total_tokens": 110,
    })

    result = get_aggregation_by_model()

    assert len(result) == 2

    gpt4o = next(r for r in result if r["model"] == "gpt-4o")
    assert gpt4o["total_prompt_tokens"] == 150
    assert gpt4o["total_completion_tokens"] == 60
    assert gpt4o["total_tokens"] == 210
    assert gpt4o["record_count"] == 2

    claude = next(r for r in result if r["model"] == "claude-3-5-sonnet")
    assert claude["total_tokens"] == 110
    assert claude["record_count"] == 1


def test_aggregation_by_workflow(tmp_path, monkeypatch) -> None:
    """get_aggregation_by_workflow returns correct aggregation."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    # Insert test records
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "code-review",
        "prompt_tokens": 100, "completion_tokens": 40, "total_tokens": 140,
    })
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "summarize",
        "prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70,
    })
    write_record({
        "provider": "anthropic", "model": "claude-3-5-sonnet", "workflow": "code-review",
        "prompt_tokens": 80, "completion_tokens": 30, "total_tokens": 110,
    })

    result = get_aggregation_by_workflow()

    assert len(result) == 2

    code_review = next(r for r in result if r["workflow"] == "code-review")
    assert code_review["total_tokens"] == 250
    assert code_review["record_count"] == 2

    summarize = next(r for r in result if r["workflow"] == "summarize")
    assert summarize["total_tokens"] == 70
    assert summarize["record_count"] == 1


def test_aggregation_with_date_range(tmp_path, monkeypatch) -> None:
    """Aggregation queries support date range filtering."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    # Insert records with different timestamps
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "A",
        "timestamp": "2026-07-01T10:00:00Z",
        "prompt_tokens": 100, "completion_tokens": 40, "total_tokens": 140,
    })
    write_record({
        "provider": "openai", "model": "gpt-4o", "workflow": "B",
        "timestamp": "2026-07-02T10:00:00Z",
        "prompt_tokens": 50, "completion_tokens": 20, "total_tokens": 70,
    })

    # Filter by date range
    result = get_aggregation_by_model(
        start_date="2026-07-01T00:00:00Z",
        end_date="2026-07-01T23:59:59Z",
    )

    assert len(result) == 1
    assert result[0]["model"] == "gpt-4o"
    assert result[0]["total_tokens"] == 140
    assert result[0]["record_count"] == 1


def test_integrity_check_after_writes(tmp_path, monkeypatch) -> None:
    """Database integrity check passes after multiple writes."""
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("TOKEN_USAGE_DB", str(db_path))

    for i in range(100):
        write_record({
            "provider": "openai",
            "model": "gpt-4o",
            "workflow": "test",
            "prompt_tokens": i,
            "completion_tokens": i + 1,
            "total_tokens": 2 * i + 1,
        })

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("PRAGMA integrity_check")
    assert cursor.fetchone()[0] == "ok"
    conn.close()
