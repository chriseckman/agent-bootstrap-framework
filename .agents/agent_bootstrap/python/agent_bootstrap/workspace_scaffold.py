from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any, Dict

TEMPLATE_DIR = Path('.agents/agent_bootstrap/templates')
SEED_WORKSPACE_DIR = Path('.agents/agent_bootstrap/seed/workspace')


def render_template(text: str, context: Dict[str, str]) -> str:
    for key, value in context.items():
        text = text.replace(f'{{{{{key}}}}}', value)
    return text


def _write_if_missing(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        path.write_text(content, encoding='utf-8')


def _copy_seed_tree(source_repo_root: Path, workspace_root: Path) -> None:
    seed = source_repo_root / SEED_WORKSPACE_DIR
    for item in seed.rglob('*'):
        rel = item.relative_to(seed)
        target = workspace_root / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
        elif not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)


def _generated_workspace_readme(workspace_id: str) -> str:
    return (
        f"# Generated Outputs for {workspace_id}\n\n"
        "Use this area for machine-generated or preview artifacts tied to this workspace.\n\n"
        "Examples include phase-run assistant outputs, migration reports, and preview exports.\n"
    )


def scaffold_workspace_into(
    source_repo_root: Path,
    destination_repo_root: Path,
    manifest: Dict[str, Any],
    state: Dict[str, Any],
) -> None:
    workspace_root = destination_repo_root / 'docs' / 'workspaces' / manifest['workspace_id']
    taskpack_root = destination_repo_root / '.agents' / 'task-packs' / 'workspaces' / manifest['workspace_id']
    generated_root = destination_repo_root / 'docs' / 'generated' / 'workspaces' / manifest['workspace_id']
    _copy_seed_tree(source_repo_root, workspace_root)
    for sub in ['active', 'backlog', 'blocked', 'completed']:
        (taskpack_root / sub).mkdir(parents=True, exist_ok=True)
    generated_root.mkdir(parents=True, exist_ok=True)
    _write_if_missing(generated_root / 'README.md', _generated_workspace_readme(manifest['workspace_id']))

    context = {
        'WORKSPACE_ID': manifest['workspace_id'],
        'WORKSPACE_NAME': manifest['workspace_name'],
        'MODE': manifest['mode'],
        'WORK_TYPE': manifest['work_type'],
        'HAS_FRONTEND': 'true' if manifest.get('has_frontend') else 'false',
        'NEEDS_DESIGN_EXPLORATION': 'true' if manifest.get('needs_design_exploration') else 'false',
        'HAS_EXISTING_DESIGN': 'true' if manifest.get('has_existing_design') else 'false',
        'RISK_TIER': str(manifest.get('risk_tier', 1)),
        'INITIAL_PHASE': state.get('current_phase', 'brief'),
    }

    def render(name: str) -> str:
        return render_template((source_repo_root / TEMPLATE_DIR / name).read_text(encoding='utf-8'), context)

    _write_if_missing(workspace_root / 'AGENTS.md', render('WORKSPACE_AGENTS.template.md'))
    _write_if_missing(workspace_root / 'workspace.json', json.dumps(manifest, indent=2) + '\n')
    _write_if_missing(workspace_root / 'status' / 'workspace-status.json', json.dumps(state, indent=2) + '\n')

    _write_if_missing(workspace_root / '01-brief' / 'PROJECT_BRIEF.md', render('PROJECT_BRIEF.template.md'))
    _write_if_missing(workspace_root / '02-planning' / 'PRD.md', render('PRD.template.md'))
    _write_if_missing(workspace_root / '02-planning' / 'UX_SPEC.md', render('UX_SPEC.template.md'))
    _write_if_missing(workspace_root / '02-planning' / 'UI_SURFACE_MAP.md', render('UI_SURFACE_MAP.template.md'))
    _write_if_missing(workspace_root / '02-planning' / 'TECH_SPEC.md', render('TECH_SPEC.template.md'))
    _write_if_missing(workspace_root / '02-planning' / 'TASK_GRAPH.md', render('TASK_GRAPH.template.md'))
    _write_if_missing(workspace_root / '08-learnings' / 'LESSONS_LEARNED.md', render('LESSON.template.md'))

    if manifest['mode'] == 'brownfield':
        _write_if_missing(workspace_root / '00-current-state' / 'CURRENT_STATE.md', render('CURRENT_STATE.template.md'))
        _write_if_missing(workspace_root / '00-current-state' / 'CONSTRAINTS.md', render('CONSTRAINTS.template.md'))
        _write_if_missing(workspace_root / '00-current-state' / 'GAP_ANALYSIS.md', render('GAP_ANALYSIS.template.md'))
        _write_if_missing(workspace_root / '00-current-state' / 'SAFE_CHANGE_BOUNDARIES.md', render('SAFE_CHANGE_BOUNDARIES.template.md'))
        _write_if_missing(workspace_root / '00-current-state' / 'MIGRATION_PLAN.md', render('MIGRATION_PLAN.template.md'))

    if manifest.get('has_frontend'):
        if manifest.get('needs_design_exploration'):
            _write_if_missing(workspace_root / '03-design' / 'stitch' / 'prompts' / 'PROMPT-v1.md', render('STITCH_PROMPT.template.md'))
            _write_if_missing(workspace_root / '03-design' / 'stitch' / 'selected-directions' / 'SELECTED_DIRECTION.md', render('SELECTED_DIRECTION.template.md'))
        _write_if_missing(workspace_root / '04-build-handoff' / 'DESIGN_HANDOFF.md', render('DESIGN_HANDOFF.template.md'))
        _write_if_missing(workspace_root / '04-build-handoff' / 'UI_SPEC.md', render('UI_SPEC.template.md'))

    if manifest['work_type'] not in {'docs-only', 'design-only', 'emergency-patch'}:
        _write_if_missing(workspace_root / '04-build-handoff' / 'ACCEPTANCE_TESTS.md', render('ACCEPTANCE_TESTS.template.md'))
        _write_if_missing(workspace_root / '04-build-handoff' / 'TEST_STRATEGY.md', render('TEST_STRATEGY.template.md'))
        _write_if_missing(taskpack_root / 'active' / 'TP-main.md', render('TASK_PACK.template.md'))
        _write_if_missing(workspace_root / '06-validation' / 'VALIDATION_REPORT.md', render('VALIDATION_REPORT.template.md'))
    elif manifest['work_type'] in {'bugfix', 'emergency-patch'}:
        _write_if_missing(taskpack_root / 'active' / 'TP-main.md', render('TASK_PACK.template.md'))
        _write_if_missing(workspace_root / '06-validation' / 'VALIDATION_REPORT.md', render('VALIDATION_REPORT.template.md'))

    if manifest['work_type'] == 'bugfix':
        _write_if_missing(workspace_root / '04-build-handoff' / 'ACCEPTANCE_TESTS.md', render('ACCEPTANCE_TESTS.template.md'))
        _write_if_missing(workspace_root / '04-build-handoff' / 'TEST_STRATEGY.md', render('TEST_STRATEGY.template.md'))

    if manifest['risk_tier'] >= 2 and manifest['work_type'] not in {'docs-only', 'design-only'}:
        _write_if_missing(workspace_root / '07-rollout' / 'ROLLOUT_PLAN.md', render('ROLLOUT_PLAN.template.md'))


def scaffold_workspace(repo_root: Path, manifest: Dict[str, Any], state: Dict[str, Any]) -> None:
    scaffold_workspace_into(repo_root, repo_root, manifest, state)
