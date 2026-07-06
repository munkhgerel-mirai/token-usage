"""Token usage tracking and summary utilities."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable, Sequence


@dataclass(frozen=True)
class TokenUsageRecord:
    """A single AI token usage measurement."""

    workflow: str
    model: str
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal = Decimal("0")

    def __post_init__(self) -> None:
        if not self.workflow.strip():
            raise ValueError("workflow is required")
        if not self.model.strip():
            raise ValueError("model is required")
        if self.input_tokens < 0:
            raise ValueError("input_tokens must be non-negative")
        if self.output_tokens < 0:
            raise ValueError("output_tokens must be non-negative")
        if self.cost_usd < 0:
            raise ValueError("cost_usd must be non-negative")

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens

    @classmethod
    def from_mapping(cls, row: dict[str, str]) -> "TokenUsageRecord":
        return cls(
            workflow=_required(row, "workflow"),
            model=_required(row, "model"),
            input_tokens=_non_negative_int(row, "input_tokens"),
            output_tokens=_non_negative_int(row, "output_tokens"),
            cost_usd=_non_negative_decimal(row, "cost_usd", default="0"),
        )


@dataclass(frozen=True)
class TokenUsageSummary:
    """Aggregate token usage totals."""

    record_count: int
    input_tokens: int
    output_tokens: int
    cost_usd: Decimal

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.output_tokens

    @property
    def average_tokens_per_record(self) -> float:
        if self.record_count == 0:
            return 0.0
        return self.total_tokens / self.record_count


def summarize_usage(records: Iterable[TokenUsageRecord]) -> TokenUsageSummary:
    items = list(records)
    return TokenUsageSummary(
        record_count=len(items),
        input_tokens=sum(record.input_tokens for record in items),
        output_tokens=sum(record.output_tokens for record in items),
        cost_usd=sum((record.cost_usd for record in items), Decimal("0")),
    )


def summarize_by_workflow(records: Iterable[TokenUsageRecord]) -> dict[str, TokenUsageSummary]:
    grouped: dict[str, list[TokenUsageRecord]] = {}
    for record in records:
        grouped.setdefault(record.workflow, []).append(record)
    return {workflow: summarize_usage(items) for workflow, items in sorted(grouped.items())}


def read_usage_csv(path: Path) -> list[TokenUsageRecord]:
    with path.open(newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return [TokenUsageRecord.from_mapping(row) for row in reader]


def render_summary(
    summary: TokenUsageSummary,
    *,
    by_workflow: dict[str, TokenUsageSummary] | None = None,
) -> str:
    lines = [
        "Token Usage Summary",
        f"Records: {summary.record_count}",
        f"Input tokens: {summary.input_tokens}",
        f"Output tokens: {summary.output_tokens}",
        f"Total tokens: {summary.total_tokens}",
        f"Average tokens/record: {summary.average_tokens_per_record:.2f}",
        f"Cost USD: {_format_usd(summary.cost_usd)}",
    ]

    if by_workflow:
        lines.append("")
        lines.append("By workflow:")
        for workflow, workflow_summary in by_workflow.items():
            lines.append(
                "- "
                f"{workflow}: {workflow_summary.total_tokens} tokens, "
                f"{_format_usd(workflow_summary.cost_usd)}"
            )

    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Summarize AI token usage.")
    parser.add_argument(
        "csv_path",
        nargs="?",
        type=Path,
        help="CSV with workflow, model, input_tokens, output_tokens, and optional cost_usd columns.",
    )
    parser.add_argument(
        "--by-workflow",
        action="store_true",
        help="Include per-workflow totals.",
    )
    args = parser.parse_args(argv)

    records = read_usage_csv(args.csv_path) if args.csv_path else []
    grouped = summarize_by_workflow(records) if args.by_workflow else None
    print(render_summary(summarize_usage(records), by_workflow=grouped))
    return 0


def _required(row: dict[str, str], key: str) -> str:
    value = row.get(key, "").strip()
    if not value:
        raise ValueError(f"{key} is required")
    return value


def _non_negative_int(row: dict[str, str], key: str) -> int:
    value = _required(row, key)
    try:
        parsed = int(value)
    except ValueError as exc:
        raise ValueError(f"{key} must be an integer") from exc
    if parsed < 0:
        raise ValueError(f"{key} must be non-negative")
    return parsed


def _non_negative_decimal(row: dict[str, str], key: str, *, default: str) -> Decimal:
    value = row.get(key, default).strip() or default
    try:
        parsed = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"{key} must be a decimal") from exc
    if parsed < 0:
        raise ValueError(f"{key} must be non-negative")
    return parsed


def _format_usd(value: Decimal) -> str:
    return f"${value.quantize(Decimal('0.0001'))}"


if __name__ == "__main__":
    raise SystemExit(main())
