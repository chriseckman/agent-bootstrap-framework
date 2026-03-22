# Workflow: Bootstrap Project

## Goal

Start from a short project brief and generate the minimum planning doc chain needed for design and implementation.

## Inputs

- `docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md`
- root `AGENTS.md`
- `docs/workspaces/<workspace-id>/AGENTS.md`
- `.agents/standards/`
- any reference screenshots or product constraints

## Outputs

- `docs/workspaces/<workspace-id>/02-planning/PRD.md`
- `docs/workspaces/<workspace-id>/02-planning/UX_SPEC.md`
- `docs/workspaces/<workspace-id>/02-planning/UI_SURFACE_MAP.md`
- `docs/workspaces/<workspace-id>/02-planning/TECH_SPEC.md`
- `docs/workspaces/<workspace-id>/02-planning/TASK_GRAPH.md`

## Steps

1. Read the project brief.
2. Extract explicit requirements and constraints.
3. Separate hard requirements from inferred assumptions.
4. Generate the first-pass planning docs as `Draft`.
5. Add the workspace links to `docs/workspaces/INDEX.md`.
6. Stop for review.

## Exit criteria

The planning docs should be complete enough for a human to approve or redirect, even if some details remain marked as open questions.
