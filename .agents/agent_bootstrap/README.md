
# agent-bootstrap support assets

This directory holds framework-only support material used to bootstrap and guide work inside a real project repo.

## What belongs here

- templates
- prompting and process guides
- reference context
- examples
- seed workspace files
- bootstrap-only helper scripts
- framework internal tests

## What should not live here

Do not store the active project's live workspace docs here. Active work belongs in:

- `docs/workspaces/<workspace-id>/`
- `.agents/task-packs/workspaces/<workspace-id>/`

That separation makes the framework reusable while keeping current project work easy to review.
