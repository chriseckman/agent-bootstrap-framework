
# Greenfield Quick Start

1. Create or refine the project brief with the orchestrator or by editing `docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md`.
2. Run the orchestrator `init` flow with `mode=greenfield`.
3. Scaffold the first workspace docs with `python scripts/orchestrator.py new-workspace --workspace-id <workspace-id> --workspace-name "<name>"`.
4. Draft the planning layer:
   - `02-planning/PRD.md`
   - `02-planning/UX_SPEC.md`
   - `02-planning/UI_SURFACE_MAP.md`
   - `02-planning/TECH_SPEC.md`
   - `02-planning/TASK_GRAPH.md`
5. Review and approve the planning layer.
6. If there is front-end work, decide whether design exploration is needed.
7. Generate or refine:
   - `03-design/stitch/`
   - `04-build-handoff/DESIGN_HANDOFF.md`
   - `04-build-handoff/UI_SPEC.md`
   - `04-build-handoff/ACCEPTANCE_TESTS.md`
   - `04-build-handoff/TEST_STRATEGY.md`
   - `.agents/task-packs/workspaces/<workspace-id>/active/TP-main.md`
8. Implement only from the approved task pack.
9. Run validation, including E2E for critical paths.
10. Capture learnings and archive completed task packs or the whole workspace when the initiative is done.
