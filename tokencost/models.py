"""Pricing & Log Schemas for tokencost."""

import json
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ModelRate(BaseModel):
    """Defines prompt and completion costs per 1,000 tokens in USD."""

    prompt_cost_per_1k: float
    completion_cost_per_1k: float


class RateSheet(BaseModel):
    """Mapping of LLM model identifiers to pricing rates."""

    rates: Dict[str, ModelRate] = Field(default_factory=dict)

    @classmethod
    def from_json(cls, json_data: str) -> "RateSheet":
        """Parse RateSheet from JSON string."""
        data = json.loads(json_data)
        if isinstance(data, dict) and "rates" in data:
            return cls.model_validate(data)
        if isinstance(data, dict):
            parsed_rates = {}
            for key, val in data.items():
                if isinstance(val, dict):
                    parsed_rates[key] = ModelRate.model_validate(val)
                elif isinstance(val, ModelRate):
                    parsed_rates[key] = val
            return cls(rates=parsed_rates)
        return cls.model_validate_json(json_data)

    def get(self, key: str, default: Optional[ModelRate] = None) -> Optional[ModelRate]:
        return self.rates.get(key, default)

    def __getitem__(self, key: str) -> ModelRate:
        return self.rates[key]

    def __contains__(self, key: str) -> bool:
        return key in self.rates


class LogEntry(BaseModel):
    """Raw usage log entry for an API request."""

    timestamp: str = ""
    department: str
    model: str
    prompt_tokens: int = 0
    completion_tokens: int = 0


class UsageItem(BaseModel):
    """Itemized token usage and cost for a specific department and model."""

    department: str
    model: str
    prompt_tokens: int = 0
    completion_tokens: int = 0
    prompt_cost: float = 0.0
    completion_cost: float = 0.0
    total_cost: float = 0.0


class UsageReport(BaseModel):
    """Aggregated usage report containing itemized costs and grand totals."""

    items: List[UsageItem] = Field(default_factory=list)
    total_prompt_cost: float = 0.0
    total_completion_cost: float = 0.0
    grand_total_cost: float = 0.0
