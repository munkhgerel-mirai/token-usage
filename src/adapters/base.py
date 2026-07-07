"""Base adapter interface and error types for token usage capture."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class AdapterError(Exception):
    """Raised when an adapter cannot extract usage data from a response."""

    pass


class TokenUsageAdapter(ABC):
    """Abstract adapter interface for extracting token usage from AI API responses."""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Return the provider name (e.g., 'openai', 'anthropic')."""
        raise NotImplementedError

    @abstractmethod
    def extract_usage(self, response: Any) -> dict[str, Any]:
        """Extract token usage data from an API response.

        Args:
            response: The raw API response object.

        Returns:
            A dictionary with the following keys:
            - provider (str): The provider name
            - model (str): The model name used
            - workflow (str): The workflow label (default is caller's responsibility)
            - prompt_tokens (int): Number of prompt/input tokens
            - completion_tokens (int): Number of completion/output tokens
            - total_tokens (int): Total tokens (prompt + completion)

        Raises:
            AdapterError: If required usage fields are missing or malformed.
        """
        raise NotImplementedError
