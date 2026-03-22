
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from agent_bootstrap.gate_utils import load_gate, workflow_for_state, validate_state
from agent_bootstrap.state_utils import load_manifest, load_state

REPO_ROOT = Path(__file__).resolve().parents[4]


def run_gate_check(repo_root: Path, workspace_id: str) -> int:
    manifest = load_manifest(workspace_id, repo_root)
    state = load_state(workspace_id, repo_root)
    gate = load_gate(workflow_for_state(manifest))
    problems = validate_state(repo_root, manifest, state, gate)
    if problems:
        for item in problems:
            print(item)
        return 1
    print('OK')
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Validate one workspace against its gate path')
    parser.add_argument('--workspace-id', required=True)
    args = parser.parse_args()
    return run_gate_check(REPO_ROOT, args.workspace_id)


if __name__ == '__main__':
    raise SystemExit(main())
