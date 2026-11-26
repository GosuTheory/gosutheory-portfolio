import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # reasoning-toolkit/


def test_config_lists_both_engines_with_oracle():
    from reasoning_servers import load_config

    cfg = load_config(str(ROOT / "config" / "reasoning-config.json"))
    assert cfg["formal-logic"]["oracle"] == "local"
    assert cfg["graph-of-thought"]["oracle"] is None
    for engine in ("formal-logic", "graph-of-thought"):
        assert cfg[engine]["lanes"] == ["local", "subagent", "remote"]


def test_mcp_json_valid():
    data = json.loads((ROOT / ".mcp.json").read_text())
    servers = data["mcpServers"]
    for name in ("formal_logic", "graph_of_thought", "ledger"):
        assert name in servers


def test_remote_lane_uses_managed_connector():
    # The reasoning.services engines are managed claude.ai connectors, not a
    # bespoke HTTP server with a token. The remote lane calls their tools directly.
    from reasoning_servers import load_config

    cfg = load_config(str(ROOT / "config" / "reasoning-config.json"))
    fl = cfg["formal-logic"]["remote"]
    assert fl["enabled_when"] == "connector"
    assert fl["tools"]["entails"] == "mcp__Formal_Logic__entails"
    assert fl["tools"]["fol_prove"] == "mcp__Formal_Logic__fol_prove"
    got = cfg["graph-of-thought"]["remote"]
    assert got["tools"]["seed"] == "mcp__Graph_of_Thought__seed"
