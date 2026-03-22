
# Documentation Standards

## Status metadata

Major docs should include frontmatter with:

- status
- doc_type
- workspace_id
- workspace_name
- owner
- last_updated
- review_required

## Status meanings

- `Draft`: agent-authored or human-authored but not approved
- `Approved`: reviewed and accepted by a human
- `Deprecated`: no longer source of truth
- `Example`: sample only

## Naming

Within workspaces, use stable phase-local filenames such as:

- `PROJECT_BRIEF.md`
- `PRD.md`
- `UX_SPEC.md`
- `UI_SURFACE_MAP.md`
- `UI_SPEC.md`
- `TECH_SPEC.md`
- `TASK_GRAPH.md`
- `ACCEPTANCE_TESTS.md`
- `TEST_STRATEGY.md`
- `VALIDATION_REPORT.md`

Task packs should live under:

- `.agents/task-packs/workspaces/<workspace-id>/active/TP-main.md`

## Cross-linking

Every live workspace should be indexed in `docs/workspaces/INDEX.md`.

## Example docs

Keep examples under `.agents/agent-bootstrap/examples/`. Do not treat them as active source of truth.
