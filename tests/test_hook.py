"""Unit and integration tests for the hook layer."""

from io import StringIO
from time import perf_counter
from unittest.mock import MagicMock, patch

import pytest

from src.adapters.anthropic_adapter import AnthropicAdapter
from src.adapters.base import AdapterError
from src.hook import TokenUsageHook, default_hook
from src.storage import get_connection


@pytest.fixture(autouse=True)
def setup_env_for_hook_tests(tmp_path, monkeypatch) -> None:
    """Use a test-specific DB path so hook tests do not pollute the project root."""
    monkeypatch.setenv("TOKEN_USAGE_DB", str(tmp_path / "hook_usage.db"))


def _mock_adapter(
    *,
    model: str = "gpt-4o",
    prompt_tokens: int = 100,
    completion_tokens: int = 40,
) -> MagicMock:
    adapter = MagicMock()
    adapter.provider_name = "openai"
    adapter.extract_usage.return_value = {
        "provider": "openai",
        "model": model,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": prompt_tokens + completion_tokens,
    }
    return adapter


def _usage_rows() -> list[tuple]:
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT provider, model, workflow, prompt_tokens, completion_tokens, total_tokens
            FROM usage_records
            ORDER BY id
            """
        )
        return cursor.fetchall()
    finally:
        conn.close()


def test_hook_init_with_default_adapter() -> None:
    """Hook initializes with OpenAIAdapter by default."""
    hook = TokenUsageHook()
    assert hook.adapter.provider_name == "openai"
    assert hook.workflow == "default"


def test_hook_init_with_custom_workflow() -> None:
    """Hook accepts custom workflow label."""
    hook = TokenUsageHook(workflow="test-workflow")
    assert hook.workflow == "test-workflow"


def test_hook_decorator_mode_success() -> None:
    """Hook decorator captures usage from a function call."""
    hook = TokenUsageHook(workflow="decorator-test")
    mock_adapter = _mock_adapter()
    hook.adapter = mock_adapter

    @hook
    def mock_api_call():
        return {"id": "test"}

    result = mock_api_call()

    assert result == {"id": "test"}
    mock_adapter.extract_usage.assert_called_once_with({"id": "test"})
    assert _usage_rows() == [("openai", "gpt-4o", "decorator-test", 100, 40, 140)]


def test_hook_direct_response_mode_success() -> None:
    """Hook can record usage from an already returned response object."""
    hook = TokenUsageHook(workflow="direct-test")
    response = {
        "model": "gpt-4o",
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 5,
        },
    }

    result = hook(response)

    assert result is response
    assert _usage_rows() == [("openai", "gpt-4o", "direct-test", 10, 5, 15)]


def test_hook_decorator_mode_preserves_return_value() -> None:
    """Hook decorator preserves the return value of wrapped function."""
    hook = TokenUsageHook()
    hook.adapter = _mock_adapter()

    @hook
    def mock_api_call():
        return "original_result"

    result = mock_api_call()

    assert result == "original_result"


def test_hook_decorator_mode_handles_adapter_error() -> None:
    """Hook decorator logs warning on AdapterError and does not raise to caller."""
    hook = TokenUsageHook(workflow="error-test")

    mock_adapter = MagicMock()
    mock_adapter.extract_usage.side_effect = AdapterError("Missing usage field")

    hook.adapter = mock_adapter

    captured_stderr = StringIO()
    with patch("sys.stderr", captured_stderr):
        @hook
        def mock_api_call():
            return {"id": "test"}

        result = mock_api_call()

    assert result == {"id": "test"}
    assert "Warning: failed to capture usage" in captured_stderr.getvalue()
    assert _usage_rows() == []


def test_hook_decorator_mode_handles_storage_error() -> None:
    """Hook logs storage failures and still returns the API result."""
    hook = TokenUsageHook(workflow="storage-error-test")
    hook.adapter = _mock_adapter()

    captured_stderr = StringIO()
    with patch("src.hook.write_record", side_effect=RuntimeError("database is locked")):
        with patch("sys.stderr", captured_stderr):
            @hook
            def mock_api_call():
                return {"id": "test"}

            result = mock_api_call()

    assert result == {"id": "test"}
    assert "RuntimeError" in captured_stderr.getvalue()
    assert "database is locked" in captured_stderr.getvalue()
    assert _usage_rows() == []


def test_hook_context_manager_mode() -> None:
    """Hook context manager scopes wrapped calls and preserves the API result."""
    hook = TokenUsageHook(workflow="context-manager-test")
    hook.adapter = _mock_adapter(prompt_tokens=50, completion_tokens=20)

    with hook as scoped_hook:
        result = scoped_hook(lambda: {"id": "context"})()

    assert result == {"id": "context"}
    assert _usage_rows() == [("openai", "gpt-4o", "context-manager-test", 50, 20, 70)]


def test_hook_default_instance() -> None:
    """default_hook is a pre-configured instance."""
    assert isinstance(default_hook, TokenUsageHook)
    assert default_hook.adapter.provider_name == "openai"
    assert default_hook.workflow == "default"


def test_hook_overrides_default_workflow() -> None:
    """Hook overrides default workflow with provided label."""
    hook = TokenUsageHook(workflow="custom-workflow")
    hook.adapter = _mock_adapter()

    @hook
    def mock_api_call():
        return {"id": "test"}

    mock_api_call()

    assert _usage_rows() == [("openai", "gpt-4o", "custom-workflow", 100, 40, 140)]


def test_hook_records_with_custom_workflow() -> None:
    """Hook writes records with the specified workflow label."""
    hook = TokenUsageHook(workflow="test-workflow-label")
    hook.adapter = _mock_adapter()

    @hook
    def mock_api_call():
        return {"id": "test"}

    mock_api_call()

    assert _usage_rows() == [("openai", "gpt-4o", "test-workflow-label", 100, 40, 140)]


def test_hook_records_with_anthropic_adapter() -> None:
    """Hook writes Anthropic records through the common adapter contract."""
    hook = TokenUsageHook(adapter=AnthropicAdapter(), workflow="anthropic-workflow")
    response = {
        "model": "claude-3-5-sonnet",
        "usage": {
            "input_tokens": 80,
            "output_tokens": 30,
        },
    }

    result = hook(response)

    assert result is response
    assert _usage_rows() == [
        ("anthropic", "claude-3-5-sonnet", "anthropic-workflow", 80, 30, 110)
    ]


def test_hook_warning_omits_raw_response_content() -> None:
    """Malformed-response warnings do not log prompt or completion content."""
    hook = TokenUsageHook()
    response = {
        "model": "gpt-4o",
        "prompt": "SECRET_PROMPT_TEXT",
        "choices": [{"message": {"content": "SECRET_COMPLETION_TEXT"}}],
    }

    captured_stderr = StringIO()
    with patch("sys.stderr", captured_stderr):
        assert hook(response) is response

    warning = captured_stderr.getvalue()
    assert "Warning: failed to capture usage" in warning
    assert "SECRET_PROMPT_TEXT" not in warning
    assert "SECRET_COMPLETION_TEXT" not in warning
    assert _usage_rows() == []


def test_hook_overhead_p95_under_50ms() -> None:
    """Hook processing stays within the NFR-PERF-03 p95 overhead target."""
    hook = TokenUsageHook(workflow="benchmark")
    response = {
        "model": "gpt-4o",
        "usage": {
            "prompt_tokens": 100,
            "completion_tokens": 40,
        },
    }
    durations = []

    for _ in range(1000):
        started_at = perf_counter()
        hook(response)
        durations.append(perf_counter() - started_at)

    p95 = sorted(durations)[int(len(durations) * 0.95) - 1]
    assert p95 <= 0.050
