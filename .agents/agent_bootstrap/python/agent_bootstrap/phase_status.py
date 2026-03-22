
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from agent_bootstrap.gate_utils import applicable_phases, load_gate, workflow_for_state
from agent_bootstrap.state_utils import load_manifest, load_state

REPO_ROOT = Path(__file__).resolve().parents[4]


def run_phase_status(repo_root: Path, workspace_id: str) -> int:
    manifest = load_manifest(workspace_id, repo_root)
    state = load_state(workspace_id, repo_root)
    gate = load_gate(workflow_for_state(manifest))
    for phase in applicable_phases(gate, manifest):
        status = state.get('phase_status', {}).get(phase['id'], 'not_started')
        print(f"{phase['id']}: {status}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description='Print compact phase state for a workspace')
    parser.add_argument('--workspace-id', required=True)
    args = parser.parse_args()
    return run_phase_status(REPO_ROOT, args.workspace_id)


if __name__ == '__main__':
    raise SystemExit(main())
