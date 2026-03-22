
# agent-bootstrap-framework

A generated-project scaffold for agent-driven delivery with a shared framework layer, workspace-based initiative runs, Codex-ready skills, and a lightweight Python CLI orchestrator.

This layout is designed for **actual project repos**, not just the framework repo itself. It supports:

- **greenfield** projects that start from a short brief
- **brownfield** overlays inside existing repos or scoped subprojects
- **multiple concurrent or repeated runs** in the same repo through namespaced workspaces
- **docs-first execution** with gates, approvals, task packs, and testing requirements

## Core model

The repo is split into three durable layers:

1. **Repo-level framework**  
   Shared skills, workflows, standards, gates, and bootstrap assets.

2. **Shared project docs**  
   Long-lived guidance that applies across workspaces, such as testing policy, design-system rules, governance, architecture, and decisions.

3. **Workspace docs**  
   One namespace per initiative or pass. Every run gets its own workspace under `docs/workspaces/<workspace-id>/` and matching task-pack space under `.agents/task-packs/workspaces/<workspace-id>/`.

## Top-level structure

- `AGENTS.md`  
  Repo-wide operating rules and precedence.

- `.agents/`  
  Codex-facing skills, workflows, standards, gates, reviews, routing, task-pack spaces, and bootstrap-only support assets.

- `.agents/agent_bootstrap/`  
  Templates, guides, examples, reference material, bootstrap-only helper scripts, and framework internal tests. These help bootstrap work without polluting the active project surface.

- `docs/shared/`  
  Durable shared docs for governance, testing, design system, architecture, patterns, operations, and decisions.

- `docs/workspaces/`  
  Namespaced initiative folders. Run the framework multiple times by creating additional workspaces instead of duplicating the whole framework.

- `docs/generated/`  
  Intermediate and machine-generated outputs such as phase-run reports, previews, and migration artifacts.

- `scripts/`  
  Thin, project-facing Python entry points, centered on `orchestrator.py`.

- `tests/`  
  Reserved for real project or application tests in generated repos.

- `.agents/agent_bootstrap/tests/`  
  Framework internal tests for the scaffold itself.

- `src/`  
  Placeholder for real application code. Replace or expand with `app/`, `packages/`, `services/`, or your actual code layout.

## Important design choice

This scaffold intentionally keeps the **framework machinery shared** while keeping **initiative docs isolated**. That means:

- you do **not** create a whole new root-level framework folder for each pass
- you **do** create a new workspace for each initiative, migration stream, or bounded delivery cycle

## Brownfield support

For brownfield repos, use this as an **overlay**:

- install it at the repo root when the whole repo is in scope
- or install it at a subproject root when only one app or package is in scope

The brownfield process starts with current-state assessment, constraints, safe change boundaries, and migration planning before design or implementation.

## Quick start

1. Read `START_HERE.md`
2. Read `AGENTS.md`
3. Read `docs/shared/operations/REPO_LAYOUTS.md`
4. Choose the right path:
   - `QUICKSTART_GREENFIELD.md`
   - `QUICKSTART_BROWNFIELD.md`
   - `QUICKSTART_ORCHESTRATOR.md`
5. Create your first workspace:
   ```bash
   python scripts/orchestrator.py init
   ```

## Example content

Reference examples live under:

- `.agents/agent_bootstrap/examples/workspaces/`

They are intentionally **not** placed in `docs/workspaces/` so the live project area stays clean.

## Testing policy in one line

Every initiative gets a test strategy. Critical paths get automated end-to-end coverage unless a documented skip is explicitly approved.

## Framework version

See `FRAMEWORK_VERSION.md`.
