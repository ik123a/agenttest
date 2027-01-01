# AgentTest

![Tests](https://img.shields.io/github/actions/workflow/status/ik123a/agenttest/ci.yml?branch=master)
![License](https://img.shields.io/github/license/ik123a/agenttest)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)

**pytest for AI agents** – deterministic testing of non-deterministic systems

## The Problem

AI agents are unreliable because they combine memory, tool use, and non-deterministic reasoning. Existing tools like LangSmith and Langfuse give you observability, but not **testability**. You can see what happened, but you can't write assertions against it.

## The Solution

AgentTest gives you the first framework to write deterministic, replayable, end-to-end tests for any agent built with LangChain, LlamaIndex, or custom code.

> **Get the standalone skill:** [AgentTest Deterministic Agent Testing on Gumroad — $15](https://ishaanova13.gumroad.com/l/agenttest-deterministic-qa) · [All-3 bundle — $34](https://ishaanova13.gumroad.com/l/agent-skills-bundle-all-3)

```python
from agenttest import AgentTest

def test_weather_agent():
    agent = build_agent()
    with AgentTest(agent) as test:
        # Mock external tools
        test.mock_tool("get_weather", return_value={"temp": 22, "condition": "sunny"})
        
        # Run the agent
        response = test.run("What's the weather in Tokyo?")
        
        # Assertions
        test.assert_tool_called("get_weather", times=1)
        test.assert_tool_called_with("get_weather", arguments={"city": "Tokyo"})
        test.assert_memory_contains("last_city", "Tokyo")
        test.assert_output_matches(regex=r"22.*sunny")
```

## Architecture

```mermaid
flowchart LR
    A[Your Test] --> B[AgentTest Context]
    B --> C[Agent Proxy]
    C --> D{Agent}
    D --> E[Tool Calls]
    D --> F[Memory]
    D --> G[Response]
    E --> H[Mock Registry]
    H --> I[Tool Mocks]
    F --> J[Memory Assertions]
    G --> K[Output Assertions]
    E --> L[Trace Recorder]
    L --> M[(SQLite DB)]
    M --> N[Replay Engine]
```

**Flow:** Test → Context wraps agent → Proxy intercepts calls → Mocks replace real tools → Recorder logs events → Assertions verify behavior

## Features

- **Tool Mocking** – Replace real tools with mocks, verify call sequences
- **Memory Assertions** – Check agent's short-term and semantic memory
- **Output Validation** – Regex, JSON schema, or LLM judge evaluation
- **Trace Recording** – SQLite + msgpack for deterministic replay
- **Scenario Files** – YAML/JSON multi-step test workflows
- **Local Test Infrastructure** – Trace storage and deterministic assertions run locally, no Docker needed

LLM judge assertions call the configured model through LiteLLM and may require
provider credentials, network access, and usage fees. Their judgments can vary,
even with temperature set to zero. Responses must contain a boolean `passed`, a
finite numeric `score` from 0 to 1, and string `reasoning`; malformed responses fail
validation. The unit tests use fake provider responses and make no LLM calls.

## Installation

```bash
# Install from source (not yet published on PyPI — note: PyPI's "agenttest" package belongs to a different author)
git clone https://github.com/ik123a/agenttest.git
cd agenttest
pip install -e .
```

## Quick Start

```python
import pytest
from agenttest import AgentTest

def test_my_agent():
    agent = MyAgent()
    with AgentTest(agent) as test:
        test.mock_tool("api_call", return_value={"status": "ok"})
        
        response = test.run("Do something")
        
        test.assert_tool_called("api_call")
        test.assert_output_contains("success")
```

## Why AgentTest?

| Tool | What It Does | AgentTest Difference |
|------|--------------|---------------------|
| pytest | Unit testing | Can't handle LLM calls or memory |
| LangSmith | Observability | No assertions, no mocking |
| deepeval | Single output eval | No multi-turn, no tool simulation |
| AgentTest | **Full agent testing** | Tools + memory + replay + scenarios |

## Supported Frameworks

- **LangChain** – AgentExecutor, LCEL chains
- **LlamaIndex** – AgentRunner, ReActAgent  
- **Custom** – Any agent with invoke/run interface

## Documentation

- [Quick Start](docs/quickstart.md)
- [Assertion API](docs/assertions.md)
- [Mocking Tools](docs/mocking.md)
- [Scenario Files](docs/scenarios.md)
- [Replay Mode](docs/replay.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License - see [LICENSE](LICENSE) for details.
