from decimal import Decimal

import pytest

from src.token_usage_core import (
    TokenUsageRecord,
    main,
    read_usage_csv,
    render_summary,
    summarize_by_workflow,
    summarize_usage,
)


def test_summarize_usage_totals_records_tokens_and_cost() -> None:
    records = [
        TokenUsageRecord("setup", "gpt-test", 100, 40, Decimal("0.0100")),
        TokenUsageRecord("setup", "gpt-test", 25, 35, Decimal("0.0040")),
        TokenUsageRecord("inception", "gpt-test", 10, 5, Decimal("0.0015")),
    ]

    summary = summarize_usage(records)

    assert summary.record_count == 3
    assert summary.input_tokens == 135
    assert summary.output_tokens == 80
    assert summary.total_tokens == 215
    assert summary.cost_usd == Decimal("0.0155")
    assert summary.average_tokens_per_record == pytest.approx(71.6667, rel=0.0001)


def test_summarize_by_workflow_returns_sorted_workflow_totals() -> None:
    records = [
        TokenUsageRecord("setup", "gpt-test", 100, 40, Decimal("0.0100")),
        TokenUsageRecord("inception", "gpt-test", 10, 5, Decimal("0.0015")),
        TokenUsageRecord("setup", "gpt-test", 25, 35, Decimal("0.0040")),
    ]

    grouped = summarize_by_workflow(records)

    assert list(grouped) == ["inception", "setup"]
    assert grouped["inception"].total_tokens == 15
    assert grouped["setup"].total_tokens == 200
    assert grouped["setup"].cost_usd == Decimal("0.0140")


def test_record_rejects_negative_values() -> None:
    with pytest.raises(ValueError, match="input_tokens must be non-negative"):
        TokenUsageRecord("setup", "gpt-test", -1, 0)


def test_read_usage_csv_parses_records(tmp_path) -> None:
    csv_path = tmp_path / "usage.csv"
    csv_path.write_text(
        "workflow,model,input_tokens,output_tokens,cost_usd\n"
        "setup,gpt-test,100,50,0.0123\n"
        "inception,gpt-test,10,5,0.0010\n",
        encoding="utf-8",
    )

    records = read_usage_csv(csv_path)

    assert records == [
        TokenUsageRecord("setup", "gpt-test", 100, 50, Decimal("0.0123")),
        TokenUsageRecord("inception", "gpt-test", 10, 5, Decimal("0.0010")),
    ]


def test_render_summary_includes_grouped_workflow_lines() -> None:
    records = [
        TokenUsageRecord("setup", "gpt-test", 100, 40, Decimal("0.0100")),
        TokenUsageRecord("inception", "gpt-test", 10, 5, Decimal("0.0015")),
    ]

    rendered = render_summary(
        summarize_usage(records),
        by_workflow=summarize_by_workflow(records),
    )

    assert "Total tokens: 155" in rendered
    assert "Cost USD: $0.0115" in rendered
    assert "- inception: 15 tokens, $0.0015" in rendered
    assert "- setup: 140 tokens, $0.0100" in rendered


def test_main_prints_csv_summary(tmp_path, capsys) -> None:
    csv_path = tmp_path / "usage.csv"
    csv_path.write_text(
        "workflow,model,input_tokens,output_tokens,cost_usd\n"
        "setup,gpt-test,100,50,0.0123\n",
        encoding="utf-8",
    )

    assert main([str(csv_path), "--by-workflow"]) == 0

    output = capsys.readouterr().out
    assert "Token Usage Summary" in output
    assert "Records: 1" in output
    assert "Total tokens: 150" in output
    assert "- setup: 150 tokens, $0.0123" in output
