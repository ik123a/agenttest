"""
Replay command implementation.
"""

from __future__ import annotations

import json

from rich.console import Console
from rich.text import Text

from agenttest.core.replay import ReplayEngine

console = Console()


def replay_run(run_id: str, trace_dir: str = "./.agenttest/traces") -> None:
    """
    Replay a previous test run.
    
    Args:
        run_id: Test run ID to replay
        trace_dir: Directory containing traces
    """
    console.print(f"[bold]Replaying run: {run_id}[/bold]")
    
    try:
        engine = ReplayEngine(trace_dir)
        count = 0
        for count, event in enumerate(engine.replay(run_id), start=1):
            event_type = event.get("event_type", "unknown")
            data = event.get("data", {})
            
            if event_type == "user_message":
                console.print(Text.assemble(("User: ", "blue"), str(data.get("content", ""))))
            elif event_type == "agent_response":
                output = data.get("output", "")
                if not isinstance(output, str):
                    output = json.dumps(output, ensure_ascii=False)
                snippet = output[:100] + ("..." if len(output) > 100 else "")
                console.print(Text.assemble(("Agent: ", "green"), snippet))
            elif event_type == "tool_call":
                console.print(Text.assemble(("Tool: ", "yellow"), str(data.get("name", ""))))
        
        console.print(f"\n[green]Replay complete: {count} events[/green]")
        
    except FileNotFoundError:
        console.print(f"[red]Run not found: {run_id}[/red]")
        raise SystemExit(1)
    except Exception as e:
        console.print(f"[red]Replay error: {e}[/red]")
        raise SystemExit(1)
