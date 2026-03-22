
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from agent_bootstrap.gate_utils import applicable_phases, load_gate, missing_outputs, workflow_for_state
from agent_bootstrap.state_utils import load_manifest, load_state

REPO_ROOT = Path(__file__).resolve().parents[4]


def run_check_doc_chain(repo_root: Path, workspace_id: str) -> int:
    manifest = load_manifest(workspace_id, repo_root)
    state = load_state(workspace_id, repo_root)
    gate = load_gate(workflow_for_state(manifest))
    missing = []
    for phase in applicable_phases(gate, manifest):
        miss = missing_outputs(repo_root, state, phase)
        if miss:
            missing.append((phase['id'], miss))
    if not missing:
        print('Document chain looks complete for the current workflow path.')
        return 0
    print('Missing outputs:')
    for phase_id, items in missing:
        print(f'- {phase_id}')
        for item in items:
            print(f'  - {item}')
    return 1


def main() -> int:
    parser = argparse.ArgumentParser(description='Check whether a workspace document chain is complete for its workflow path')
    parser.add_argument('--workspace-id', required=True)
    args = parser.parse_args()
    return run_check_doc_chain(REPO_ROOT, args.workspace_id)


if __name__ == '__main__':
    raise SystemExit(main())
