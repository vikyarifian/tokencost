"""Token cost calculator module for tokencost."""

from typing import Dict, Iterable, List, Tuple
from tokencost.models import LogEntry, RateSheet, UsageItem, UsageReport


def calculate_costs(entries: Iterable[LogEntry], rates: RateSheet) -> UsageReport:
    """Calculate token usage and cost breakdown grouped by department and model."""
    grouped: Dict[Tuple[str, str], Dict[str, float]] = {}

    for entry in entries:
        key = (entry.department, entry.model)
        if key not in grouped:
            grouped[key] = {
                "prompt_tokens": 0.0,
                "completion_tokens": 0.0,
                "prompt_cost": 0.0,
                "completion_cost": 0.0,
            }

        rate = rates.get(entry.model)
        prompt_rate = rate.prompt_cost_per_1k if rate else 0.0
        completion_rate = rate.completion_cost_per_1k if rate else 0.0

        p_cost = (entry.prompt_tokens / 1000.0) * prompt_rate
        c_cost = (entry.completion_tokens / 1000.0) * completion_rate

        grouped[key]["prompt_tokens"] += entry.prompt_tokens
        grouped[key]["completion_tokens"] += entry.completion_tokens
        grouped[key]["prompt_cost"] += p_cost
        grouped[key]["completion_cost"] += c_cost

    items: List[UsageItem] = []
    total_prompt_cost = 0.0
    total_completion_cost = 0.0
    grand_total_cost = 0.0

    for (dep, mod), data in grouped.items():
        p_cost = data["prompt_cost"]
        c_cost = data["completion_cost"]
        tot_cost = p_cost + c_cost

        items.append(
            UsageItem(
                department=dep,
                model=mod,
                prompt_tokens=int(data["prompt_tokens"]),
                completion_tokens=int(data["completion_tokens"]),
                prompt_cost=p_cost,
                completion_cost=c_cost,
                total_cost=tot_cost,
            )
        )

        total_prompt_cost += p_cost
        total_completion_cost += c_cost
        grand_total_cost += tot_cost

    return UsageReport(
        items=items,
        total_prompt_cost=total_prompt_cost,
        total_completion_cost=total_completion_cost,
        grand_total_cost=grand_total_cost,
    )
