
# Start Here

Use this file when opening a generated project repo for the first time.

## Read in this order

1. `README.md`
2. `AGENTS.md`
3. `docs/shared/operations/REPO_LAYOUTS.md`
4. `docs/workspaces/README.md`
5. `docs/generated/README.md`
6. `docs/shared/governance/QUALITY_GATES.md`
7. `docs/shared/testing/TESTING_POLICY.md`
8. `.agents/agent_bootstrap/guides/START_HERE.md`

## Choose your path

- `QUICKSTART_GREENFIELD.md` for net-new work
- `QUICKSTART_BROWNFIELD.md` for existing systems
- `QUICKSTART_ORCHESTRATOR.md` for the guided CLI

## First files to customize in a new repo

- `AGENTS.md`
- `docs/shared/design-system/figma-links.md`
- `docs/shared/design-system/design-system.md`
- `docs/shared/testing/TESTING_POLICY.md`
- `.agents/gates/*.json`
- `scripts/orchestrator.py` defaults if your team needs different paths

## First action

Create a workspace instead of manually spreading docs across the repo:

```bash
python scripts/orchestrator.py init
```
