
# Repository Agent Instructions

## Scope

These instructions apply to the whole project repo. More specific `AGENTS.md` files may appear inside workspaces or code areas to narrow the rules.

## Read order

For initiative work, read in this order:

1. `docs/workspaces/INDEX.md`
2. the target workspace manifest at `docs/workspaces/<workspace-id>/workspace.json`
3. the target workspace state at `docs/workspaces/<workspace-id>/status/workspace-status.json`
4. the applicable gate in `.agents/gates/`
5. the relevant workflow in `.agents/workflows/`
6. the source-of-truth docs referenced by the task pack or current phase
7. the nearest local `AGENTS.md` files from root to leaf

## Precedence

When guidance conflicts, use this order:

1. explicit human instruction in the current task
2. approved task pack
3. approved acceptance tests, validation report, and test strategy
4. approved design handoff and approved design direction
5. approved UI spec
6. approved tech spec
7. approved PRD and UX docs
8. shared governance and standards in `docs/shared/`
9. templates, examples, and legacy docs

## Core rules

- Do not skip a required phase without recording an explicit skip with reason, approver, and alternate source.
- Do not invent requirements that are not grounded in approved docs.
- Do not modify files outside the allowed scope in the task pack.
- For brownfield work, assess current state before proposing broad redesign.
- Treat critical-path E2E coverage as mandatory unless the skip policy explicitly says otherwise.
- Record assumptions and open questions instead of quietly filling gaps.
- Keep workspace-specific work inside its workspace namespace.

## Workspace model

- Use one workspace per initiative, modernization stream, or bounded delivery pass.
- Do not mix unrelated efforts into the same workspace.
- Keep shared, durable guidance in `docs/shared/`.
- Keep bootstrap-only assets in `.agents/agent_bootstrap/`.

## Lifecycle rules

- Drafted docs are not approved truth.
- A phase is not complete until required outputs exist and approval requirements are met.
- Superseded docs must be archived or clearly marked as superseded.
- Completed workspaces should be archived or frozen, not silently reused for unrelated work.

## Validation rules

Before marking implementation complete, run the required validation commands listed in the task pack and test strategy.

## Escalation rules

Stop and escalate when:

- approved docs conflict
- a current-state constraint blocks the requested change
- the change touches auth, billing, security, permissions, or shared infra without explicit approval
- required test data or environments are missing
- the design handoff is missing critical states or accessibility requirements

## Suggested use of skills

- use `template-completer` when drafting from templates
- use `brownfield-intake` for current-state assessment
- use `design-to-code` for UI handoff translation
- use `test-planner` and `e2e-generator` for validation planning and coverage
