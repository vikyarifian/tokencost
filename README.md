# tokencost

CLI tool for parsing API logs and calculating internal LLM token usage costs across company services.

`tokencost` reads structured log entries (or JSON log lines), validates them against defined pricing rate sheets, and produces aggregated cost summaries for monthly departmental billing.

## Installation

Ensure Python 3.14+ is installed, then install locally:

```bash
pip install .
```

## Quick Start

Parse a log file directly:

```bash
tokencost --rates config/rates.json --input logs/app-2026-03.log
```

Pipe stdin log streams directly into `tokencost`:

```bash
cat /var/log/llm-gateway.log | tokencost --rates config/rates.json --format json
```

## Configuration Schema

Supply rate sheets structured with prompt/completion prices per 1k tokens:

```json
{
  "rates": {
    "gpt-4o": {
      "prompt_cost_per_1k": 0.0025,
      "completion_cost_per_1k": 0.0100
    },
    "claude-3-5-sonnet": {
      "prompt_cost_per_1k": 0.0030,
      "completion_cost_per_1k": 0.0150
    }
  }
}
```

## Usage Options

- `--rates, -r`: Path to JSON rate sheet file (required).
- `--input, -i`: Path to log file (default: stdin).
- `--format, -f`: Output format (`table` or `json`). Default: `table`.
- `--verbose, -v`: Display unparseable line errors on stdout.