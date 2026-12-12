"""Pricing & Log Schemas for tokencost."""

import json
from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ModelRate(BaseModel):
    """Defines prompt and completion costs per 1,000 tokens in USD."""

    prompt_cost_per_1k: float
    completion_cost_per_1k: float


