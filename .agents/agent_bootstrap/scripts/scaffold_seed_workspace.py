#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
INTERNAL_PYTHON_ROOT = REPO_ROOT / '.agents' / 'agent_bootstrap' / 'python'
if str(INTERNAL_PYTHON_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERNAL_PYTHON_ROOT))

from agent_bootstrap.state_utils import add_history, create_manifest, create_state  # type: ignore
from agent_bootstrap.workspace_scaffold import scaffold_workspace_into  # type: ignore


def main() -> int:
    parser = argparse.ArgumentParser(description='Render a seed workspace into an arbitrary output root')
    parser.add_argument('--output-root', required=True, help='Destination repo-like root where docs/ and .agents/ should be created')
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
    manifest = create_manifest(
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
    state = create_state(
        workspace_id=args.workspace_id,
        workspace_name=args.workspace_name,
        mode=args.mode,
        work_type=args.work_type,
        risk_tier=args.risk_tier,
    )
    add_history(state, 'workspace-preview-scaffolded', 'scaffold_seed_workspace.py')
    destination = Path(args.output_root).resolve()
    scaffold_workspace_into(REPO_ROOT, destination, manifest, state)
    print(f'Rendered workspace preview into: {destination}')
    print(f'Workspace docs: {destination / "docs" / "workspaces" / args.workspace_id}')
    print(f'Task packs: {destination / ".agents" / "task-packs" / "workspaces" / args.workspace_id}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
