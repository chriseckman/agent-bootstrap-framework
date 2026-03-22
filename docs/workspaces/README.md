
# Workspaces

Every framework run should happen inside a workspace namespace.

## Naming convention

Use IDs like:

- `WS-2026-001-mission-control`
- `WS-2026-002-billing-modernization`

Each workspace should contain:

- `workspace.json`
- `status/workspace-status.json`
- `decisions/`
- `archive/`
- phase directories such as `01-brief/`, `02-planning/`, `03-design/`, and so on
- a local `AGENTS.md`

Generated previews and phase-run outputs should go under `docs/generated/workspaces/<workspace-id>/`, not inside the approved workspace doc chain.
