
from __future__ import annotations

import sys
import unittest
from pathlib import Path

FRAMEWORK_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = FRAMEWORK_ROOT.parents[1]
INTERNAL_PYTHON_ROOT = FRAMEWORK_ROOT / 'python'
if str(INTERNAL_PYTHON_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERNAL_PYTHON_ROOT))

from agent_bootstrap.gate_utils import phase_applies


class GateUtilsTests(unittest.TestCase):
    def test_minimum_risk_tier(self) -> None:
        phase = {'conditions': {'minimum_risk_tier': 2}}
        manifest = {'risk_tier': 1, 'work_type': 'frontend-only'}
        self.assertFalse(phase_applies(phase, manifest))
        manifest['risk_tier'] = 2
        self.assertTrue(phase_applies(phase, manifest))

    def test_not_work_types(self) -> None:
        phase = {'conditions': {'always': True, 'not_work_types': ['docs-only']}}
        manifest = {'work_type': 'docs-only'}
        self.assertFalse(phase_applies(phase, manifest))


if __name__ == '__main__':
    unittest.main()
