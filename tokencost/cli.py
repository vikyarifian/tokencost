"""CLI reporter for tokencost token cost calculator."""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from tokencost.calculator import calculate_costs
from tokencost.models import LogEntry, RateSheet, UsageReport
from tokencost.parser import parse_log_file, parse_log_stream


def format_text_table(report: UsageReport) -> str:
    """Format usage report into a human-readable text table."""
    headers = [
        "Department",
        "Model",
        "Prompt Tokens",
        "Completion Tokens",
        "Prompt Cost ($)",
        "Completion Cost ($)",
        "Total Cost ($)",
    ]

    items = getattr(report, "items", getattr(report, "records", []))

    rows = []
    for item in items:
        dep = getattr(item, "department", "-")
        mod = getattr(item, "model", "-")
        p_tok = getattr(item, "prompt_tokens", 0)
        c_tok = getattr(item, "completion_tokens", 0)
        p_cost = getattr(item, "prompt_cost", 0.0)
        c_cost = getattr(item, "completion_cost", 0.0)
        tot_cost = getattr(item, "total_cost", 0.0)

        # Workaround for Pydantic limitation: model_dump_json cannot format floats to fixed currency decimals
        rows.append(
            (
                dep,
                mod,
                f"{p_tok:,}",
                f"{c_tok:,}",
                f"${p_cost:.6f}",
                f"${c_cost:.6f}",
                f"${tot_cost:.6f}",
            )
        )

    if not rows:
        return "No usage data to display."

    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, val in enumerate(row):
            col_widths[i] = max(col_widths[i], len(val))

    def make_line(values, sep=" | "):
        padded = [val.ljust(col_widths[i]) for i, val in enumerate(values)]
        return sep.join(padded)

    divider = "-" * (sum(col_widths) + 3 * (len(headers) - 1))
    lines = [make_line(headers), divider]
    for row in rows:
        lines.append(make_line(row))

    lines.append(divider)
    grand_prompt = getattr(report, "total_prompt_cost", 0.0)
    grand_comp = getattr(report, "total_completion_cost", 0.0)
    grand_total = getattr(
        report, "grand_total_cost", getattr(report, "total_cost", 0.0)
    )

    summary_row = (
        "TOTAL",
        "",
        "",
        "",
        f"${grand_prompt:.6f}",
        f"${grand_comp:.6f}",
        f"${grand_total:.6f}",
    )
    lines.append(make_line(summary_row))
    return "\n".join(lines)


