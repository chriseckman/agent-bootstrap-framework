
# .agents

This directory contains the active operating layer for Codex and other agents.

## Keep at top level

These subdirectories stay first-class because they are part of the ongoing life of the project and should remain easy for both humans and Codex to discover:

- `skills/`
- `workflows/`
- `standards/`
- `gates/`
- `reviews/`
- `routing/`
- `task-packs/`

## Bootstrap-only assets

Bootstrap helpers, templates, examples, seed files, reference material, and framework-only helper scripts live under:

- `.agents/agent-bootstrap/`

That keeps the real project surface clean while preserving a reusable scaffold inside the repo.
