from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

FRAMEWORK_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = FRAMEWORK_ROOT.parents[1]
INTERNAL_PYTHON_ROOT = FRAMEWORK_ROOT / 'python'
if str(INTERNAL_PYTHON_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERNAL_PYTHON_ROOT))

from agent_bootstrap.workspace_scaffold import scaffold_workspace_into


class WorkspaceScaffoldTests(unittest.TestCase):
    def test_scaffold_workspace_into_creates_generated_root_and_taskpacks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            source_repo = REPO_ROOT
            dest_repo = Path(tmp)
            manifest = {
                'workspace_id': 'WS-2026-003-preview',
                'workspace_name': 'Preview',
                'mode': 'greenfield',
                'work_type': 'frontend-only',
                'target_paths': ['src/'],
                'has_frontend': True,
                'needs_design_exploration': True,
                'has_existing_design': False,
                'risk_tier': 2,
            }
            state = {
                'workspace_id': 'WS-2026-003-preview',
                'workspace_name': 'Preview',
                'current_phase': 'brief',
                'phase_status': {},
                'documents': {},
            }
            scaffold_workspace_into(source_repo, dest_repo, manifest, state)
            self.assertTrue((dest_repo / 'docs' / 'workspaces' / 'WS-2026-003-preview' / 'workspace.json').exists())
            self.assertTrue((dest_repo / '.agents' / 'task-packs' / 'workspaces' / 'WS-2026-003-preview' / 'active' / 'TP-main.md').exists())
            self.assertTrue((dest_repo / 'docs' / 'generated' / 'workspaces' / 'WS-2026-003-preview' / 'README.md').exists())
            self.assertTrue((dest_repo / 'docs' / 'workspaces' / 'WS-2026-003-preview' / 'decisions' / 'README.md').exists())
            self.assertTrue((dest_repo / 'docs' / 'workspaces' / 'WS-2026-003-preview' / 'archive' / 'README.md').exists())


if __name__ == '__main__':
    unittest.main()
