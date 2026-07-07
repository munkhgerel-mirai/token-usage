"""Unit tests for provider adapters."""

from typing import Any
from unittest.mock import MagicMock

import pytest

from src.adapters.anthropic_adapter import AnthropicAdapter
from src.adapters.base import AdapterError, TokenUsageAdapter
from src.adapters.openai_adapter import OpenAIAdapter


class MockAdapter(TokenUsageAdapter):
    """Concrete adapter for testing the abstract base class."""

    @property
    def provider_name(self) -> str:
        return "mock"

    def extract_usage(self, response: Any) -> dict[str, Any]:
        raise NotImplementedError


def test_abstract_adapter_cannot_be_instantiated() -> None:
    """Abstract base class cannot be instantiated directly."""
    with pytest.raises(TypeError):
        TokenUsageAdapter()  # type: ignore


def test_mock_adapter_has_provider_name() -> None:
    """Concrete adapter implements provider_name property."""
    adapter = MockAdapter()
    assert adapter.provider_name == "mock"


def test_openai_adapter_extract_usage_success() -> None:
    """OpenAI adapter extracts usage from a valid response."""
    adapter = OpenAIAdapter()

    # Mock response as a dict (simplified)
    mock_response = {
        "id": "chatcmpl-123",
        "model": "gpt-4o",
        "usage": {
            "prompt_tokens": 100,
            "completion_tokens": 40,
            "total_tokens": 140,
        },
    }

    result = adapter.extract_usage(mock_response)

    assert result["provider"] == "openai"
    assert result["model"] == "gpt-4o"
    assert result["workflow"] == "default"
    assert result["prompt_tokens"] == 100
    assert result["completion_tokens"] == 40
    assert result["total_tokens"] == 140


def test_openai_adapter_extract_usage_with_object_response() -> None:
    """OpenAI adapter extracts usage from an object-like response."""
    adapter = OpenAIAdapter()

    # Mock response as an object with attributes
    mock_response = MagicMock()
    mock_response.model = "gpt-4-turbo"
    mock_response.usage = {
        "prompt_tokens": 50,
        "completion_tokens": 25,
        "total_tokens": 75,
    }

    result = adapter.extract_usage(mock_response)

    assert result["provider"] == "openai"
    assert result["model"] == "gpt-4-turbo"
    assert result["prompt_tokens"] == 50
    assert result["completion_tokens"] == 25
    assert result["total_tokens"] == 75


def test_openai_adapter_missing_usage_field_raises() -> None:
    """OpenAI adapter raises AdapterError when usage field is missing."""
    adapter = OpenAIAdapter()

    mock_response = {"id": "chatcmpl-123", "model": "gpt-4o"}

    with pytest.raises(AdapterError, match="missing 'usage'"):
        adapter.extract_usage(mock_response)


def test_openai_adapter_missing_model_field_raises() -> None:
    """OpenAI adapter raises AdapterError when model field is missing."""
    adapter = OpenAIAdapter()

    mock_response = {"id": "chatcmpl-123", "usage": {"prompt_tokens": 100, "completion_tokens": 40}}

    with pytest.raises(AdapterError, match="missing 'model'"):
        adapter.extract_usage(mock_response)


def test_openai_adapter_missing_tokens_in_usage_raises() -> None:
    """OpenAI adapter raises AdapterError when tokens are missing from usage."""
    adapter = OpenAIAdapter()

    mock_response = {
        "id": "chatcmpl-123",
        "model": "gpt-4o",
        "usage": {"prompt_tokens": 100},  # missing completion_tokens
    }

    with pytest.raises(AdapterError, match="missing required fields"):
        adapter.extract_usage(mock_response)


def test_openai_adapter_non_integer_tokens_raises() -> None:
    """OpenAI adapter raises AdapterError when tokens are not integers."""
    adapter = OpenAIAdapter()

    mock_response = {
        "id": "chatcmpl-123",
        "model": "gpt-4o",
        "usage": {"prompt_tokens": "one hundred", "completion_tokens": 40},
    }

    with pytest.raises(AdapterError, match="must be integers"):
        adapter.extract_usage(mock_response)


def test_openai_adapter_default_workflow() -> None:
    """OpenAI adapter returns 'default' workflow when not specified."""
    adapter = OpenAIAdapter()

    mock_response = {
        "id": "chatcmpl-123",
        "model": "gpt-4o",
        "usage": {"prompt_tokens": 100, "completion_tokens": 40},
    }

    result = adapter.extract_usage(mock_response)
    assert result["workflow"] == "default"


def test_anthropic_adapter_extract_usage_success() -> None:
    """Anthropic adapter extracts usage from a valid dict response."""
    adapter = AnthropicAdapter()

    mock_response = {
        "id": "msg_123",
        "model": "claude-3-5-sonnet",
        "usage": {
            "input_tokens": 100,
            "output_tokens": 40,
        },
    }

    result = adapter.extract_usage(mock_response)

    assert result["provider"] == "anthropic"
    assert result["model"] == "claude-3-5-sonnet"
    assert result["workflow"] == "default"
    assert result["prompt_tokens"] == 100
    assert result["completion_tokens"] == 40
    assert result["total_tokens"] == 140


def test_anthropic_adapter_extract_usage_with_object_response() -> None:
    """Anthropic adapter extracts usage from an object-like response."""
    adapter = AnthropicAdapter()

    usage = MagicMock()
    usage.input_tokens = 50
    usage.output_tokens = 25
    mock_response = MagicMock()
    mock_response.model = "claude-3-opus"
    mock_response.usage = usage

    result = adapter.extract_usage(mock_response)

    assert result["provider"] == "anthropic"
    assert result["model"] == "claude-3-opus"
    assert result["prompt_tokens"] == 50
    assert result["completion_tokens"] == 25
    assert result["total_tokens"] == 75


def test_anthropic_adapter_default_workflow() -> None:
    """Anthropic adapter returns 'default' workflow when not specified."""
    adapter = AnthropicAdapter()

    mock_response = {
        "id": "msg_123",
        "model": "claude-3-5-haiku",
        "usage": {"input_tokens": 100, "output_tokens": 40},
    }

    result = adapter.extract_usage(mock_response)
    assert result["workflow"] == "default"


def test_anthropic_adapter_missing_usage_field_raises() -> None:
    """Anthropic adapter raises AdapterError when usage field is missing."""
    adapter = AnthropicAdapter()

    mock_response = {"id": "msg_123", "model": "claude-3-5-sonnet"}

    with pytest.raises(AdapterError, match="missing 'usage'"):
        adapter.extract_usage(mock_response)


def test_anthropic_adapter_missing_model_field_raises() -> None:
    """Anthropic adapter raises AdapterError when model field is missing."""
    adapter = AnthropicAdapter()

    mock_response = {"id": "msg_123", "usage": {"input_tokens": 100, "output_tokens": 40}}

    with pytest.raises(AdapterError, match="missing 'model'"):
        adapter.extract_usage(mock_response)


def test_anthropic_adapter_missing_tokens_in_usage_raises() -> None:
    """Anthropic adapter raises AdapterError when token fields are missing."""
    adapter = AnthropicAdapter()

    mock_response = {
        "id": "msg_123",
        "model": "claude-3-5-sonnet",
        "usage": {"input_tokens": 100},
    }

    with pytest.raises(AdapterError, match="missing required token fields"):
        adapter.extract_usage(mock_response)


def test_anthropic_adapter_non_integer_tokens_raises() -> None:
    """Anthropic adapter raises AdapterError when tokens are not integers."""
    adapter = AnthropicAdapter()

    mock_response = {
        "id": "msg_123",
        "model": "claude-3-5-sonnet",
        "usage": {"input_tokens": "one hundred", "output_tokens": 40},
    }

    with pytest.raises(AdapterError, match="must be integers"):
        adapter.extract_usage(mock_response)


def test_anthropic_adapter_error_message_omits_raw_response_content() -> None:
    """Anthropic adapter errors avoid raw prompt or completion content."""
    adapter = AnthropicAdapter()

    mock_response = {
        "id": "msg_123",
        "model": "claude-3-5-sonnet",
        "prompt": "SECRET_PROMPT_TEXT",
        "content": [{"text": "SECRET_COMPLETION_TEXT"}],
        "usage": {"input_tokens": "one hundred", "output_tokens": 40},
    }

    with pytest.raises(AdapterError) as exc:
        adapter.extract_usage(mock_response)

    message = str(exc.value)
    assert "SECRET_PROMPT_TEXT" not in message
    assert "SECRET_COMPLETION_TEXT" not in message
