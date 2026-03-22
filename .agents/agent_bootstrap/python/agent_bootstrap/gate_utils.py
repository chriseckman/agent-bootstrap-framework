
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

GATES_DIR = Path('.agents/gates')


def workflow_for_state(manifest: Dict[str, Any]) -> str:
    work_type = manifest.get('work_type', '')
    mode = manifest.get('mode', 'greenfield')
    if work_type in {'docs-only', 'design-only', 'bugfix', 'emergency-patch'}:
        return work_type
    return mode


def load_gate(workflow_id: str) -> Dict[str, Any]:
    path = GATES_DIR / f'{workflow_id}.json'
    if not path.exists():
        raise FileNotFoundError(f'Gate file not found: {path}')
    return json.loads(path.read_text(encoding='utf-8'))


def render_pattern(pattern: str, workspace_id: str) -> str:
    return pattern.replace('{workspace_id}', workspace_id)


def _not_work_types(phase: Dict[str, Any], manifest: Dict[str, Any]) -> bool:
    blocked = phase.get('conditions', {}).get('not_work_types', [])
    return manifest.get('work_type') not in blocked


def phase_applies(phase: Dict[str, Any], manifest: Dict[str, Any]) -> bool:
    conditions = phase.get('conditions', {})
    if conditions.get('always'):
        return _not_work_types(phase, manifest)
    if 'has_frontend' in conditions and bool(manifest.get('has_frontend')) != bool(conditions['has_frontend']):
        return False
    if 'needs_design_exploration' in conditions and bool(manifest.get('needs_design_exploration')) != bool(conditions['needs_design_exploration']):
        return False
    if 'minimum_risk_tier' in conditions and int(manifest.get('risk_tier', 1)) < int(conditions['minimum_risk_tier']):
        return False
    if 'mode' in conditions and manifest.get('mode') != conditions['mode']:
        return False
    return _not_work_types(phase, manifest)


def applicable_phases(gate: Dict[str, Any], manifest: Dict[str, Any]) -> List[Dict[str, Any]]:
    return [phase for phase in gate.get('phases', []) if phase_applies(phase, manifest)]


def phase_outputs(phase: Dict[str, Any], workspace_id: str) -> List[str]:
    return [render_pattern(p, workspace_id) for p in phase.get('expected_outputs', [])]


def phase_inputs(phase: Dict[str, Any], workspace_id: str) -> List[str]:
    return [render_pattern(p, workspace_id) for p in phase.get('required_inputs', [])]


def missing_inputs(repo_root: Path, state: Dict[str, Any], phase: Dict[str, Any]) -> List[str]:
    workspace_id = state['workspace_id']
    docs = state.get('documents', {})
    missing = []
    for path in phase_inputs(phase, workspace_id):
        if not (repo_root / path).exists() and docs.get(path) not in {'draft', 'in_review', 'approved'}:
            missing.append(path)
    return missing


def missing_outputs(repo_root: Path, state: Dict[str, Any], phase: Dict[str, Any]) -> List[str]:
    workspace_id = state['workspace_id']
    docs = state.get('documents', {})
    missing = []
    for path in phase_outputs(phase, workspace_id):
        if not (repo_root / path).exists() and docs.get(path) not in {'draft', 'in_review', 'approved'}:
            missing.append(path)
    return missing


def next_phase(gate: Dict[str, Any], manifest: Dict[str, Any], state: Dict[str, Any]) -> Dict[str, Any] | None:
    statuses = state.get('phase_status', {})
    for phase in applicable_phases(gate, manifest):
        if statuses.get(phase['id']) not in {'approved', 'skipped'}:
            return phase
    return None


def validate_state(repo_root: Path, manifest: Dict[str, Any], state: Dict[str, Any], gate: Dict[str, Any]) -> List[str]:
    problems: List[str] = []
    statuses = state.get('phase_status', {})
    skips = {item.get('phase_id') for item in state.get('skips', [])}
    previous_ok = True
    for phase in applicable_phases(gate, manifest):
        status = statuses.get(phase['id'], 'not_started')
        if not previous_ok and status in {'drafted', 'approved'}:
            problems.append(f"Phase {phase['id']} is marked {status} even though an earlier applicable phase is incomplete")
        if status in {'drafted', 'approved'}:
            miss_in = missing_inputs(repo_root, state, phase)
            miss_out = missing_outputs(repo_root, state, phase)
            if miss_in:
                problems.append(f"Phase {phase['id']} is missing inputs: {', '.join(miss_in)}")
            if miss_out:
                problems.append(f"Phase {phase['id']} is missing outputs: {', '.join(miss_out)}")
        if status == 'skipped' and phase['id'] not in skips:
            problems.append(f"Phase {phase['id']} is marked skipped without a skip record")
        previous_ok = status in {'approved', 'skipped'}
    return problems
