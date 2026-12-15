"""Log Stream & File Parser for tokencost."""

import json
from pathlib import Path
from typing import Iterable, Iterator, List

from tokencost.models import LogEntry


def parse_log_stream(stream: Iterable[str]) -> Iterator[LogEntry]:
    """Parse JSON lines from an iterable stream into LogEntry objects."""
    for line in stream:
        line_str = line.strip()
        if not line_str:
            continue
        data = json.loads(line_str)
        if hasattr(LogEntry, "model_validate"):
            yield LogEntry.model_validate(data)
        else:
            yield LogEntry(**data)


