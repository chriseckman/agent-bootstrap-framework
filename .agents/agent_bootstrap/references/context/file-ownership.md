# File Ownership

Use this file to document which directories are safe for agents to edit for each domain.

## Example format

- `src/features/*` -> feature implementation agents
- `src/components/shared/*` -> shared UI owners and careful edits only
- `src/lib/api/*` -> platform or backend-adjacent owners
- `docs/workspaces/*/03-design/*` -> design and handoff generation
- `docs/workspaces/*/*` -> workspace planning and documentation agents

Document team-specific ownership as the repo grows.
