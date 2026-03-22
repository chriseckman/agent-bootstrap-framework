
# Orchestrator Quick Start

The Python CLI is intended to guide the process, not replace judgment.

## Core commands

```bash
python scripts/orchestrator.py init
python scripts/orchestrator.py new-workspace --workspace-id <workspace-id> --workspace-name "<name>"
python scripts/orchestrator.py list-workspaces
python scripts/orchestrator.py status --workspace-id <workspace-id>
python scripts/orchestrator.py phase-status --workspace-id <workspace-id>
python scripts/orchestrator.py next --workspace-id <workspace-id>
python scripts/orchestrator.py check-doc-chain --workspace-id <workspace-id>
python scripts/orchestrator.py gate-check --workspace-id <workspace-id>
python scripts/orchestrator.py run-phase --workspace-id <workspace-id> --phase planning --dry-run
python scripts/orchestrator.py approve-phase --workspace-id <workspace-id> --phase planning --approver <name>
python scripts/orchestrator.py validate --workspace-id <workspace-id>
python scripts/orchestrator.py doctor --workspace-id <workspace-id>
```

## What the CLI does

- asks a small set of intake questions
- records a workspace manifest and process state under `docs/workspaces/<workspace-id>/`
- writes phase-run assistant output into `docs/generated/workspaces/<workspace-id>/`
- loads phase gates from `.agents/gates/`
- blocks unsafe progression when required docs are missing
- supports explicit skips with reasons and approvers
- can shell out to `codex exec` for bounded steps
- keeps multiple initiatives isolated through workspace IDs

## Safe defaults

- front-end phases are skipped when `has_frontend=false`
- design exploration is skipped when `needs_design_exploration=false`
- brownfield flows require current-state assessment before planning
- rollout can be gated by risk tier
- critical validation phases remain blocked until required docs and approvals exist
