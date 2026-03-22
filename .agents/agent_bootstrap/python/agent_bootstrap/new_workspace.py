
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from agent_bootstrap.state_utils import add_history, create_manifest, create_state, save_manifest, save_state
from agent_bootstrap.workspace_scaffold import scaffold_workspace

REPO_ROOT = Path(__file__).resolve().parents[4]


def run_new_workspace(
    repo_root: Path,
    *,
    workspace_id: str,
    workspace_name: str,
    mode: str,
    work_type: str,
    target_paths: list[str],
    has_frontend: bool,
    needs_design_exploration: bool,
    has_existing_design: bool,
    risk_tier: int,
) -> int:
    manifest = create_manifest(
        workspace_id=workspace_id,
        workspace_name=workspace_name,
        mode=mode,
        work_type=work_type,
        target_paths=target_paths,
        has_frontend=has_frontend,
        needs_design_exploration=needs_design_exploration,
        has_existing_design=has_existing_design,
        risk_tier=risk_tier,
    )
    state = create_state(
        workspace_id=workspace_id,
        workspace_name=workspace_name,
        mode=mode,
        work_type=work_type,
        risk_tier=risk_tier,
    )
    add_history(state, 'workspace-scaffolded', 'new-workspace')
    save_manifest(manifest, repo_root)
    save_state(state, repo_root)
    scaffold_workspace(repo_root, manifest, state)
    print(f'Scaffolded workspace: {workspace_id}')
    print(f'Manifest: {repo_root / "docs" / "workspaces" / workspace_id / "workspace.json"}')
    print(f'State: {repo_root / "docs" / "workspaces" / workspace_id / "status" / "workspace-status.json"}')
    print(f'Generated outputs: {repo_root / "docs" / "generated" / "workspaces" / workspace_id}')
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Scaffold a workspace using framework templates')
    parser.add_argument('--workspace-id', required=True)
    parser.add_argument('--workspace-name', required=True)
    parser.add_argument('--mode', choices=['greenfield', 'brownfield'], default='greenfield')
    parser.add_argument('--work-type', default='frontend-only')
    parser.add_argument('--target-paths', default='src/')
    parser.add_argument('--has-frontend', action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument('--needs-design-exploration', action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument('--has-existing-design', action=argparse.BooleanOptionalAction, default=False)
    parser.add_argument('--risk-tier', type=int, default=2)
    args = parser.parse_args()

    target_paths = [item.strip() for item in args.target_paths.split(',') if item.strip()]
    return run_new_workspace(
        REPO_ROOT,
        workspace_id=args.workspace_id,
        workspace_name=args.workspace_name,
        mode=args.mode,
        work_type=args.work_type,
        target_paths=target_paths,
        has_frontend=args.has_frontend,
        needs_design_exploration=args.needs_design_exploration,
        has_existing_design=args.has_existing_design,
        risk_tier=args.risk_tier,
    )


if __name__ == '__main__':
    raise SystemExit(main())
