---
status: Example
doc_type: Task Pack
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Task Pack: Mission Control Admin UI Shell

## Objective

Implement the first frontend slice for the Mission Control admin UI shell:

- app shell
- primary navigation
- overview page skeleton
- loading and empty states for overview widgets

## Task type

frontend implementation

## Read first

- `docs/workspaces/INDEX.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/UI-mission-control-admin-ui.example.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/AT-mission-control-admin-ui.example.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/mission-control-admin-ui.example.md`
- `docs/workspaces/<workspace-id>/02-planning/TECH-mission-control-admin-ui.example.md`

## Allowed files

- `src/features/mission-control/**`
- `src/components/layout/**`
- `src/components/navigation/**`
- `tests/mission-control/**`

## Do not modify

- backend services
- unrelated routes
- global token definitions
- auth layer

## Constraints

- use the shared app shell if one exists
- preserve keyboard navigation in the sidebar
- do not implement jobs tables yet
- use mock data if backend contracts are unavailable

## Implementation steps

1. build the shell layout
2. add primary sections: Overview, Jobs, Approvals, Governance, X-Ray
3. render placeholder overview cards using approved terminology
4. add loading and empty states
5. add basic route tests
6. run validation

## Validation commands

- npm run lint
- npm run typecheck
- npm test -- mission-control
- npm run build

## Definition of done

- the navigation is present and reachable by keyboard
- overview widgets render in loading and empty states
- layout behaves correctly on desktop and tablet
- no clipped sidebar labels
- tests and build pass

## Reviewer notes

Focus review on shell layout, navigation clarity, and whether the skeleton matches the design handoff.
