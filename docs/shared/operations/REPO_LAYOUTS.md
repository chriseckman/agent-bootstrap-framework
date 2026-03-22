
# Repo Layouts

## Generated project repo

Use this scaffold as the actual project repo layout:

```text
AGENTS.md
.codex/
.agents/
docs/
scripts/
tests/
src/ or app/ or packages/
```

In generated repos, root `tests/` is reserved for real project or application tests. Framework internal tests belong under `.agents/agent_bootstrap/tests/`.

## Shared vs workspace docs

- `docs/shared/` = durable project-wide guidance
- `docs/workspaces/<workspace-id>/` = initiative-specific runs
- `docs/generated/` = intermediate and machine-generated artifacts
- `.agents/agent_bootstrap/` = bootstrap-only support assets

## Why this shape works

- root `AGENTS.md`, `.agents/skills/`, and `.codex/` stay easy for Codex to discover
- bootstrap-only material stays out of the live project surface
- multiple initiatives can run in the same repo without path collisions
