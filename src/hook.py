"""Real-time hook for capturing token usage from AI API calls."""

from __future__ import annotations

import sys
from collections.abc import Callable
from functools import wraps
from typing import Any

from src.adapters.base import TokenUsageAdapter
from src.adapters.openai_adapter import OpenAIAdapter
from src.storage import write_record


class TokenUsageHook:
    """Hook wrapper for capturing token usage from AI API calls.

    Usage (context manager):
        with TokenUsageHook(workflow="my-workflow") as hook:
            response = hook(client.chat.completions.create)(...)

    Usage (decorator):
        hook = TokenUsageHook(workflow="my-workflow")
        response = hook(client.chat.completions.create)(...)

    Usage (direct response):
        hook = TokenUsageHook(workflow="my-workflow")
        response = hook(response)
    """

    def __init__(self, adapter: TokenUsageAdapter | None = None, workflow: str = "default"):
        """Initialize the hook.

        Args:
            adapter: Adapter instance for extracting usage. If None, uses OpenAIAdapter.
            workflow: Workflow label to attach to records. Defaults to "default".
        """
        self.adapter = adapter or OpenAIAdapter()
        self.workflow = workflow

    def __call__(self, target: Any) -> Any:
        """Wrap a callable or record usage from an already returned response."""
        if not callable(target):
            self._record_usage(target)
            return target

        @wraps(target)
        def wrapper(*args, **kwargs):
            response = target(*args, **kwargs)
            self._record_usage(response)
            return response

        return wrapper

    def __enter__(self):
        """Context manager entry: no-op, returns self."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit: no-op. Usage recorded during the call."""
        return False  # Do not suppress exceptions

    def _record_usage(self, response: Any) -> None:
        """Extract usage from response and write to storage.

        Args:
            response: The API response object.

        Logs a warning to stderr for malformed responses or storage failures.
        Hook-internal exceptions are not raised to the caller (NFR-REL-01).
        """
        try:
            usage_data = self.adapter.extract_usage(response)
            # Override workflow with provided label
            usage_data["workflow"] = self.workflow
            write_record(usage_data)
        except Exception as exc:
            print(
                f"Warning: failed to capture usage ({exc.__class__.__name__}): {exc}",
                file=sys.stderr,
            )


# Convenience instance for default usage
default_hook = TokenUsageHook()
