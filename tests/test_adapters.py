"""Unit tests for provider adapters."""

from typing import Any
from unittest.mock import MagicMock

import pytest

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
