import sqlite3

import pytest
from click.testing import CliRunner

from agenttest.cli.main import cli
from agenttest.core.recorder import Recorder
from agenttest.core.replay import ReplayEngine


def trace(tmp_path):
    recorder = Recorder(str(tmp_path))
    run_id = recorder.start_run("synthetic", "custom")
    recorder.record_event(run_id, "agent_response", {"output": {"answer": "[green]fixture[/green]"}})
    recorder.record_event(run_id, "tool_call", {"name": "lookup"})
    recorder.close()
    return run_id


def test_cli_replays_structured_output_as_literal_data(tmp_path):
    run_id = trace(tmp_path)
    result = CliRunner().invoke(cli, ["replay", run_id, "--trace-dir", str(tmp_path)])
    assert result.exit_code == 0, result.exception
    assert '"answer": "[green]fixture[/green]"' in result.output
    assert "Replay complete: 2 events" in result.output


def test_closing_partial_replay_closes_sqlite_reader(tmp_path, monkeypatch):
    run_id = trace(tmp_path)
    connect = sqlite3.connect
    observed = []

    def capture_connect(*args, **kwargs):
        conn = connect(*args, **kwargs)
        observed.append(conn)
        return conn

    monkeypatch.setattr(sqlite3, "connect", capture_connect)
    events = ReplayEngine(str(tmp_path)).replay(run_id)
    assert next(events)["sequence"] == 1
    events.close()
    with pytest.raises(sqlite3.ProgrammingError, match="closed database"):
        observed[0].execute("SELECT 1")
