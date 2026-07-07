"""OpenAI adapter for token usage extraction."""

from __future__ import annotations

from typing import Any

from src.adapters.base import AdapterError, TokenUsageAdapter


class OpenAIAdapter(TokenUsageAdapter):
    """Adapter for OpenAI API responses."""

    @property
    def provider_name(self) -> str:
        return "openai"

    def extract_usage(self, response: Any) -> dict[str, Any]:
        """Extract token usage from an OpenAI API response.

        Expected response shape (simplified):
        {
            "id": "chatcmpl-...",
            "object": "chat.completion",
            "created": 1234567890,
            "model": "gpt-4o",
            "choices": [...],
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 40,
                "total_tokens": 140
            }
        }
        """
        if not hasattr(response, "usage") and not isinstance(response, dict):
            raise AdapterError("OpenAI response must have a 'usage' attribute or be a dict")

        usage_data = response.usage if hasattr(response, "usage") else response.get("usage")
        if usage_data is None:
            raise AdapterError("OpenAI response missing 'usage' field")

        if not isinstance(usage_data, dict):
            raise AdapterError("OpenAI usage field must be a dictionary")

        model = self._get_model(response)
        if not model:
            raise AdapterError("OpenAI response missing 'model' field")

        prompt_tokens = usage_data.get("prompt_tokens")
        completion_tokens = usage_data.get("completion_tokens")

        if prompt_tokens is None or completion_tokens is None:
            raise AdapterError(
                f"OpenAI usage missing required fields: prompt_tokens={prompt_tokens}, "
                f"completion_tokens={completion_tokens}"
            )

        try:
            prompt = int(prompt_tokens)
            completion = int(completion_tokens)
        except (TypeError, ValueError) as exc:
            raise AdapterError(
                f"OpenAI usage tokens must be integers: prompt_tokens={prompt_tokens}, "
                f"completion_tokens={completion_tokens}"
            ) from exc

        return {
            "provider": self.provider_name,
            "model": model,
            "workflow": "default",  # Default; caller can override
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
