
# Brownfield Quick Start

1. Decide whether the framework is being installed at the repo root or a subproject root.
2. Start the orchestrator with `mode=brownfield`.
3. Create current-state docs before changing plans or code:
   - `00-current-state/CURRENT_STATE.md`
   - `00-current-state/CONSTRAINTS.md`
   - `00-current-state/GAP_ANALYSIS.md`
   - `00-current-state/SAFE_CHANGE_BOUNDARIES.md`
   - `00-current-state/MIGRATION_PLAN.md`
4. Record target paths in the workspace manifest so the effort stays scoped.
5. Approve the current-state package.
6. Draft or update the target-state planning docs under `02-planning/`.
7. For front-end work, design within the current-state constraints and safe-change boundaries.
8. Create a rollout plan before implementation for risk tiers that require staged delivery.
9. Implement in bounded slices with explicit compatibility notes and required regression coverage.
10. Validate current and target behaviors, including regression-sensitive E2E tests.
11. Capture migration learnings and archive superseded docs.
