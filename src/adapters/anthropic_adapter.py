"""Anthropic adapter for token usage extraction."""

from __future__ import annotations

from typing import Any

from src.adapters.base import AdapterError, TokenUsageAdapter


class AnthropicAdapter(TokenUsageAdapter):
    """Adapter for Anthropic API responses."""

    @property
    def provider_name(self) -> str:
        return "anthropic"

    def extract_usage(self, response: Any) -> dict[str, Any]:
        """Extract token usage from an Anthropic API response.

        Expected response shape (simplified):
        {
            "id": "msg_...",
            "model": "claude-3-5-sonnet",
            "usage": {
                "input_tokens": 100,
                "output_tokens": 40
            }
        }
        """
        if not hasattr(response, "usage") and not isinstance(response, dict):
            raise AdapterError("Anthropic response must have a 'usage' attribute or be a dict")

        usage_data = response.usage if hasattr(response, "usage") else response.get("usage")
        if usage_data is None:
            raise AdapterError("Anthropic response missing 'usage' field")

        model = self._get_model(response)
        if not model:
            raise AdapterError("Anthropic response missing 'model' field")

        input_tokens = self._get_usage_value(usage_data, "input_tokens")
        output_tokens = self._get_usage_value(usage_data, "output_tokens")

        if input_tokens is None or output_tokens is None:
            raise AdapterError("Anthropic usage missing required token fields")

        try:
            prompt = int(input_tokens)
            completion = int(output_tokens)
        except (TypeError, ValueError) as exc:
            raise AdapterError("Anthropic usage tokens must be integers") from exc

        return {
            "provider": self.provider_name,
            "model": model,
            "workflow": "default",
            "prompt_tokens": prompt,
            "completion_tokens": completion,
            "total_tokens": prompt + completion,
        }

    def _get_model(self, response: Any) -> str | None:
        """Extract model name from response."""
        if hasattr(response, "model"):
            return response.model
        if isinstance(response, dict):
            return response.get("model")
        return None

    def _get_usage_value(self, usage_data: Any, key: str) -> Any:
        """Extract one token count from dict-like or object-like usage data."""
        if isinstance(usage_data, dict):
            return usage_data.get(key)
        if hasattr(usage_data, key):
            return getattr(usage_data, key)
        raise AdapterError("Anthropic usage field must be a dictionary or object")
