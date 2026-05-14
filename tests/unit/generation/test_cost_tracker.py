"""Unit tests for runtime LLM cost tracking."""

from __future__ import annotations

from repowise.core.generation.cost_tracker import CostTracker


async def test_codex_cli_records_tokens_with_zero_cost():
    tracker = CostTracker()

    cost = await tracker.record(
        model="codex_cli/default",
        input_tokens=1_000,
        output_tokens=500,
        operation="doc_generation",
    )

    assert cost == 0.0
    assert tracker.session_cost == 0.0
    assert tracker.session_tokens == 1_500
