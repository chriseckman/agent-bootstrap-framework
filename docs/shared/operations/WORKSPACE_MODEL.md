
# Workspace Model

A workspace is one namespaced initiative inside the repo.

Use a new workspace when:

- starting a new feature stream
- modernizing a specific brownfield surface
- documenting and validating a bounded migration
- running a docs-only or design-only pass that should not be mixed with another effort

## Shared layer

Shared docs, skills, gates, and standards remain in place across runs.

## Workspace layer

Each run gets its own:

- manifest
- status file
- phase docs
- local `AGENTS.md`
- task-pack namespace

This is the key mechanism that makes the scaffold reusable inside the same repo.
