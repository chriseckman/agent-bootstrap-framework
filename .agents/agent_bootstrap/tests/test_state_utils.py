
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

from agent_bootstrap import state_utils


class StateUtilsTests(unittest.TestCase):
    def test_create_manifest_and_state(self) -> None:
        manifest = state_utils.create_manifest(
            workspace_id='WS-2026-001-demo',
            workspace_name='Demo',
            mode='greenfield',
            work_type='frontend-only',
            target_paths=['src/'],
            has_frontend=True,
            needs_design_exploration=True,
            has_existing_design=False,
            risk_tier=2,
        )
        state = state_utils.create_state(
            workspace_id='WS-2026-001-demo',
            workspace_name='Demo',
            mode='greenfield',
            work_type='frontend-only',
            risk_tier=2,
        )
        self.assertEqual(manifest['workspace_id'], 'WS-2026-001-demo')
        self.assertEqual(state['current_phase'], 'brief')

    def test_render_workspace_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            ws = repo / 'docs' / 'workspaces' / 'WS-2026-001-demo'
            ws.mkdir(parents=True)
            (ws / 'workspace.json').write_text(json.dumps({
                'workspace_id': 'WS-2026-001-demo',
                'workspace_name': 'Demo',
                'mode': 'greenfield',
                'work_type': 'frontend-only',
                'target_paths': ['src/'],
                'risk_tier': 2,
            }))
            (ws / 'status').mkdir()
            (ws / 'status' / 'workspace-status.json').write_text(json.dumps({
                'workspace_id': 'WS-2026-001-demo',
                'workspace_name': 'Demo',
                'current_phase': 'brief',
                'phase_status': {},
                'documents': {},
            }))
            index = state_utils.render_workspace_index(repo)
            self.assertIn('WS-2026-001-demo', index)


if __name__ == '__main__':
    unittest.main()
