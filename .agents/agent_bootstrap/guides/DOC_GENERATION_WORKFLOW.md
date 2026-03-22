
# Document Generation Workflow

## Stage 0: kickoff

Inputs:
- a short human brief
- mode: greenfield or brownfield
- work type
- target paths
- whether front-end work exists

Outputs:
- workspace manifest
- workspace status
- initial workspace scaffold

## Stage 1: planning

Generate:
- `docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md`
- `docs/workspaces/<workspace-id>/02-planning/PRD.md`
- `docs/workspaces/<workspace-id>/02-planning/UX_SPEC.md`
- `docs/workspaces/<workspace-id>/02-planning/UI_SURFACE_MAP.md`
- `docs/workspaces/<workspace-id>/02-planning/TECH_SPEC.md`
- `docs/workspaces/<workspace-id>/02-planning/TASK_GRAPH.md`

## Stage 2: design

When needed, generate:
- `docs/workspaces/<workspace-id>/03-design/stitch/prompts/PROMPT-v1.md`
- `docs/workspaces/<workspace-id>/03-design/stitch/selected-directions/SELECTED_DIRECTION.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/DESIGN_HANDOFF.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/UI_SPEC.md`

## Stage 3: handoff

Generate:
- `docs/workspaces/<workspace-id>/04-build-handoff/ACCEPTANCE_TESTS.md`
- `docs/workspaces/<workspace-id>/04-build-handoff/TEST_STRATEGY.md`
- `.agents/task-packs/workspaces/<workspace-id>/active/TP-main.md`

## Stage 4: validation and learnings

Generate:
- `docs/workspaces/<workspace-id>/06-validation/VALIDATION_REPORT.md`
- `docs/workspaces/<workspace-id>/08-learnings/LESSONS_LEARNED.md`
