# Recovery Policy

When the process gets out of sync:

1. run `python scripts/orchestrator.py doctor --workspace-id <workspace-id>`
2. compare the workspace status file to the actual filesystem
3. review generated outputs under `docs/generated/workspaces/<workspace-id>/` if a phase run failed or drifted
4. mark stale or superseded docs explicitly
5. restore the workspace to the last known approved phase
6. only then resume the normal workflow
