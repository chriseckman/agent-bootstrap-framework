
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

FRAMEWORK_VERSION = '2.1.0'
WORKSPACES_DIR = Path('docs/workspaces')


def slugify(value: str) -> str:
    return value.strip().lower().replace(' ', '-').replace('_', '-')


def workspace_path(workspace_id: str, repo_root: Path | None = None) -> Path:
    base = (repo_root / WORKSPACES_DIR) if repo_root is not None else WORKSPACES_DIR
    return base / workspace_id


def manifest_path(workspace_id: str, repo_root: Path | None = None) -> Path:
    return workspace_path(workspace_id, repo_root) / 'workspace.json'


def state_path(workspace_id: str, repo_root: Path | None = None) -> Path:
    return workspace_path(workspace_id, repo_root) / 'status' / 'workspace-status.json'


def default_phase(mode: str, work_type: str) -> str:
    if work_type == 'emergency-patch':
        return 'triage'
    if mode == 'brownfield':
        return 'current_state'
    return 'brief'


def create_manifest(
    workspace_id: str,
    workspace_name: str,
    mode: str,
    work_type: str,
    target_paths: List[str],
    has_frontend: bool,
    needs_design_exploration: bool,
    has_existing_design: bool,
    risk_tier: int,
    framework_version: str = FRAMEWORK_VERSION,
) -> Dict[str, Any]:
    return {
        'framework_version': framework_version,
        'workspace_id': workspace_id,
        'workspace_name': workspace_name,
        'mode': mode,
        'work_type': work_type,
        'target_paths': target_paths,
        'has_frontend': has_frontend,
        'needs_design_exploration': needs_design_exploration,
        'has_existing_design': has_existing_design,
        'risk_tier': risk_tier,
        'owners': {
            'workspace_owner': 'TBD',
            'product_reviewer': 'TBD',
            'engineering_reviewer': 'TBD',
            'design_reviewer': 'TBD',
        },
    }


def create_state(
    workspace_id: str,
    workspace_name: str,
    mode: str,
    work_type: str,
    risk_tier: int,
    framework_version: str = FRAMEWORK_VERSION,
) -> Dict[str, Any]:
    return {
        'framework_version': framework_version,
        'workspace_id': workspace_id,
        'workspace_name': workspace_name,
        'mode': mode,
        'work_type': work_type,
        'risk_tier': risk_tier,
        'current_phase': default_phase(mode, work_type),
        'phase_status': {},
        'documents': {},
        'skips': [],
        'blockers': [],
        'history': [],
    }


def _load_json(path: Path) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f'File not found: {path}')
    return json.loads(path.read_text(encoding='utf-8'))


def load_manifest(workspace_id: str, repo_root: Path | None = None) -> Dict[str, Any]:
    return _load_json(manifest_path(workspace_id, repo_root))


def load_state(workspace_id: str, repo_root: Path | None = None) -> Dict[str, Any]:
    return _load_json(state_path(workspace_id, repo_root))


def save_manifest(manifest: Dict[str, Any], repo_root: Path | None = None) -> Path:
    path = manifest_path(manifest['workspace_id'], repo_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    return path


def save_state(state: Dict[str, Any], repo_root: Path | None = None) -> Path:
    path = state_path(state['workspace_id'], repo_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2) + '\n', encoding='utf-8')
    return path


def add_history(state: Dict[str, Any], event: str, actor: str, note: str = '') -> None:
    entry = {'event': event, 'by': actor}
    if note:
        entry['note'] = note
    state.setdefault('history', []).append(entry)


def set_phase_status(state: Dict[str, Any], phase_id: str, status: str) -> None:
    state.setdefault('phase_status', {})[phase_id] = status
    state['current_phase'] = phase_id


def set_document_status(state: Dict[str, Any], path: str, status: str) -> None:
    state.setdefault('documents', {})[path] = status


def record_skip(
    state: Dict[str, Any],
    phase_id: str,
    reason: str,
    approver: str,
    alternate_source: str = '',
) -> None:
    state.setdefault('skips', []).append(
        {
            'phase_id': phase_id,
            'reason': reason,
            'approver': approver,
            'alternate_source': alternate_source,
        }
    )
    state.setdefault('phase_status', {})[phase_id] = 'skipped'


def list_workspace_ids(repo_root: Path) -> List[str]:
    base = repo_root / WORKSPACES_DIR
    if not base.exists():
        return []
    ids = []
    for child in sorted(base.iterdir()):
        if child.is_dir() and (child / 'workspace.json').exists():
            ids.append(child.name)
    return ids


def render_workspace_index(repo_root: Path) -> str:
    lines = [
        '# Workspace Index',
        '',
        'This file is regenerated from workspace manifests and status files.',
        '',
        '| Workspace | Name | Mode | Work type | Current phase | Risk | Targets |',
        '| --- | --- | --- | --- | --- | --- | --- |',
    ]
    ids = list_workspace_ids(repo_root)
    if not ids:
        lines.append('| _none_ |  |  |  |  |  |  |')
    for workspace_id in ids:
        manifest = json.loads((repo_root / WORKSPACES_DIR / workspace_id / 'workspace.json').read_text(encoding='utf-8'))
        state = json.loads((repo_root / WORKSPACES_DIR / workspace_id / 'status' / 'workspace-status.json').read_text(encoding='utf-8'))
        targets = ', '.join(manifest.get('target_paths', []))
        lines.append(
            f"| `{workspace_id}` | {manifest.get('workspace_name','')} | {manifest.get('mode','')} | {manifest.get('work_type','')} | {state.get('current_phase','')} | {manifest.get('risk_tier','')} | {targets} |"
        )
    lines.extend([
        '',
        'For reference examples, see `.agents/agent_bootstrap/examples/workspaces/`.',
        'Generated phase outputs and previews belong under `docs/generated/workspaces/`.',
    ])
    return '\n'.join(lines) + '\n'
