
# Scripts

This directory contains the thin, project-facing Python entry points for the workspace model.

Bootstrap-only maintenance helpers live under `.agents/agent_bootstrap/scripts/`.

## Primary entry points

- `orchestrator.py`

## Common commands

```bash
python scripts/orchestrator.py init
python scripts/orchestrator.py new-workspace --workspace-id WS-2026-001-mission-control --workspace-name "Mission Control"
python scripts/orchestrator.py list-workspaces
python scripts/orchestrator.py status --workspace-id WS-2026-001-mission-control
python scripts/orchestrator.py next --workspace-id WS-2026-001-mission-control
python scripts/orchestrator.py check-doc-chain --workspace-id WS-2026-001-mission-control
python scripts/orchestrator.py gate-check --workspace-id WS-2026-001-mission-control
python scripts/orchestrator.py phase-status --workspace-id WS-2026-001-mission-control
```

The scripts intentionally use only the Python standard library.
