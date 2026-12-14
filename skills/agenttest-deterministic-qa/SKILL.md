---
name: "AgentTest Deterministic Agent Testing"
description: "Write and run deterministic tests for AI agents with tool mocking, memory assertions, regex/JSON output checks, and SQLite trace recording & replay. Use when adding tests for LangChain, LlamaIndex, or custom Python agents without burning live API tokens."
---

# AgentTest Deterministic Agent Testing

Test non-deterministic AI agents deterministically using tool mocks, call/memory/output assertions, JSON/YAML scenarios, and local SQLite trace recording & replay.

## Requirements

- **Python:** 3.10 or newer.
- **Install:** `pip install .` from this repository (provides the `agenttest` CLI and the `agenttest` package under `src/`).
- **Network / API keys:** None required for deterministic mocked/replayed tests.

## Quick Start

```python
from agenttest import AgentTest

def test_weather_agent():
    agent = build_agent()
    with AgentTest(agent, trace_dir="./.agenttest/traces") as test:
        test.mock_tool("get_weather", return_value={"temp": 22, "condition": "sunny"})
        response = test.run("What's the weather in Tokyo?")

        test.assert_tool_called("get_weather", times=1)
        test.assert_tool_called_with("get_weather", arguments={"city": "Tokyo"})
        test.assert_memory_contains("last_city", "Tokyo")
        test.assert_output_matches(regex=r"22.*sunny")
```

```bash
# Run a test suite (optionally replay recorded traces instead of live calls)
agenttest run tests/ -v
agenttest run tests/ --replay

# List and replay recorded SQLite traces
agenttest list
agenttest replay <run_id>
```

A standalone copy of this framework is published as the AgentTest Deterministic Agent Testing skill on Gumroad and Agensi.

## What it does

- Intercepts and mocks agent tool calls; asserts call counts, arguments, memory state, and regex/JSON outputs.
- Records every run to a local SQLite trace and replays it offline — $0 live API cost.
- Supports LangChain, LlamaIndex, and custom Python agents via adapters in `src/agenttest/adapters/`.
