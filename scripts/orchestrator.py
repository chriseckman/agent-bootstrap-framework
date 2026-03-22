
#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
INTERNAL_PYTHON_ROOT = REPO_ROOT / '.agents' / 'agent_bootstrap' / 'python'
if str(INTERNAL_PYTHON_ROOT) not in sys.path:
    sys.path.insert(0, str(INTERNAL_PYTHON_ROOT))

from agent_bootstrap.check_doc_chain import run_check_doc_chain
from agent_bootstrap.codex_runner import run_codex
from agent_bootstrap.gate_check import run_gate_check
from agent_bootstrap.gate_utils import (
    applicable_phases,
    load_gate,
    missing_inputs,
    missing_outputs,
    next_phase,
    validate_state,
    workflow_for_state,
)
from agent_bootstrap.new_feature import run_new_feature
from agent_bootstrap.new_workspace import run_new_workspace
from agent_bootstrap.phase_status import run_phase_status
from agent_bootstrap.state_utils import (
    add_history,
    create_manifest,
    create_state,
    list_workspace_ids,
    load_manifest,
    load_state,
    render_workspace_index,
    save_manifest,
    save_state,
    set_document_status,
    set_phase_status,
    record_skip,
)
from agent_bootstrap.workspace_scaffold import scaffold_workspace


def ask(prompt: str, default: str | None = None) -> str:
    suffix = f' [{default}]' if default is not None else ''
    value = input(f'{prompt}{suffix}: ').strip()
    return value or (default or '')


def ask_bool(prompt: str, default: bool) -> bool:
    value = ask(prompt, 'y' if default else 'n').lower()
    return value in {'y', 'yes', 'true', '1'}


def refresh_index() -> Path:
    path = REPO_ROOT / 'docs' / 'workspaces' / 'INDEX.md'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_workspace_index(REPO_ROOT), encoding='utf-8')
    return path


def _split_paths(value: str) -> list[str]:
    return [item.strip() for item in value.split(',') if item.strip()]


def _load(args: argparse.Namespace):
    manifest = load_manifest(args.workspace_id, REPO_ROOT)
    state = load_state(args.workspace_id, REPO_ROOT)
    gate = load_gate(workflow_for_state(manifest))
    return manifest, state, gate


def _scaffold_workspace(args: argparse.Namespace, *, interactive: bool) -> int:
    workspace_id = args.workspace_id or ask('Workspace id (for example WS-2026-001-mission-control)')
    workspace_name = args.workspace_name or ask('Workspace name')
    mode = args.mode or ask('Mode (greenfield/brownfield)', 'greenfield')
    work_type = args.work_type or ask(
        'Work type (frontend-only, full-stack, docs-only, design-only, bugfix, emergency-patch)',
        'frontend-only',
    )
    target_paths = _split_paths(args.target_paths or ask('Target paths (comma separated)', 'src/'))
    has_frontend = args.has_frontend if args.has_frontend is not None else ask_bool('Has front-end work?', True)
    needs_design_exploration = (
        args.needs_design_exploration
        if args.needs_design_exploration is not None
        else ask_bool('Needs design exploration?', has_frontend)
    )
    has_existing_design = (
        args.has_existing_design
        if args.has_existing_design is not None
        else ask_bool('Already has approved design?', False)
    )
    risk_tier = args.risk_tier or int(ask('Risk tier (1/2/3)', '2'))

    rc = run_new_workspace(
        REPO_ROOT,
        workspace_id=workspace_id,
        workspace_name=workspace_name,
        mode=mode,
        work_type=work_type,
        target_paths=target_paths,
        has_frontend=has_frontend,
        needs_design_exploration=needs_design_exploration,
        has_existing_design=has_existing_design,
        risk_tier=risk_tier,
    )
    if rc == 0:
        index_path = refresh_index()
        if interactive:
            print(f'Refreshed workspace index: {index_path}')
    return rc


def cmd_init(args: argparse.Namespace) -> int:
    return _scaffold_workspace(args, interactive=True)


def cmd_new_workspace(args: argparse.Namespace) -> int:
    return _scaffold_workspace(args, interactive=False)


def cmd_check_doc_chain(args: argparse.Namespace) -> int:
    return run_check_doc_chain(REPO_ROOT, args.workspace_id)


def cmd_gate_check(args: argparse.Namespace) -> int:
    return run_gate_check(REPO_ROOT, args.workspace_id)


def cmd_new_feature(args: argparse.Namespace) -> int:
    return run_new_feature()


def cmd_phase_status(args: argparse.Namespace) -> int:
    return run_phase_status(REPO_ROOT, args.workspace_id)


def cmd_list_workspaces(args: argparse.Namespace) -> int:
    ids = list_workspace_ids(REPO_ROOT)
    if not ids:
        print('No workspaces found.')
        return 0
    for workspace_id in ids:
        manifest = load_manifest(workspace_id, REPO_ROOT)
        state = load_state(workspace_id, REPO_ROOT)
        print(f"{workspace_id}: {manifest.get('workspace_name','')} | {manifest.get('mode','')} | {state.get('current_phase','')}")
    return 0


def cmd_refresh_index(args: argparse.Namespace) -> int:
    path = refresh_index()
    print(f'Refreshed {path}')
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    print(f"Workspace: {manifest['workspace_id']} - {manifest['workspace_name']}")
    print(f"Mode: {manifest['mode']} | Work type: {manifest['work_type']} | Front-end: {manifest['has_frontend']}")
    print(f"Targets: {', '.join(manifest.get('target_paths', []))}")
    print(f"Current phase: {state.get('current_phase')}")
    print('Phases:')
    for phase in applicable_phases(gate, manifest):
        status = state.get('phase_status', {}).get(phase['id'], 'not_started')
        print(f"  - {phase['id']}: {status}")
    return 0


def cmd_next(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    phase = next_phase(gate, manifest, state)
    if not phase:
        print('No next phase found. All applicable phases are approved or skipped.')
        return 0
    print(f"Next phase: {phase['id']} - {phase['label']}")
    miss_in = missing_inputs(REPO_ROOT, state, phase)
    miss_out = missing_outputs(REPO_ROOT, state, phase)
    if miss_in:
        print('Missing inputs:')
        for item in miss_in:
            print(f'  - {item}')
    if miss_out:
        print('Expected outputs not present yet:')
        for item in miss_out:
            print(f'  - {item}')
    if not miss_in and not miss_out:
        print('Phase appears ready to run or approve.')
    return 0


def _phase_by_id(gate, manifest, phase_id):
    for phase in applicable_phases(gate, manifest):
        if phase['id'] == phase_id:
            return phase
    raise SystemExit(f'Phase not applicable or unknown: {phase_id}')


def cmd_run_phase(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    phase = _phase_by_id(gate, manifest, args.phase)
    workflow_doc = REPO_ROOT / '.agents' / 'workflows' / phase.get('workflow', 'feature-delivery.md')
    output_dir = REPO_ROOT / 'docs' / 'generated' / 'workspaces' / manifest['workspace_id'] / phase['id']
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / 'assistant-last-message.md'
    prompt = (
        f"Use this repository's docs, AGENTS guidance, workspace manifest docs/workspaces/{manifest['workspace_id']}/workspace.json, "
        f"workspace state docs/workspaces/{manifest['workspace_id']}/status/workspace-status.json, and workflow {workflow_doc.relative_to(REPO_ROOT)} "
        f"to complete phase '{phase['id']}' for workspace '{manifest['workspace_id']}'. Stay within the documented process. "
        f"Write or update the expected output files for this phase and summarize blockers, assumptions, and next actions."
    )
    rc = run_codex(prompt=prompt, cwd=REPO_ROOT, output_path=output_path, dry_run=args.dry_run)
    if rc == 0:
        set_phase_status(state, phase['id'], 'drafted')
        add_history(state, f"phase-{phase['id']}-run", 'orchestrator', note='dry-run' if args.dry_run else 'executed')
        save_state(state, REPO_ROOT)
        print(f'Generated output: {output_path}')
    return rc


def cmd_approve_phase(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    _phase_by_id(gate, manifest, args.phase)
    set_phase_status(state, args.phase, 'approved')
    add_history(state, f'phase-{args.phase}-approved', args.approver)
    save_state(state, REPO_ROOT)
    print(f"Approved phase {args.phase}")
    return 0


def cmd_approve_doc(args: argparse.Namespace) -> int:
    manifest, state, _ = _load(args)
    set_document_status(state, args.doc, 'approved')
    add_history(state, 'document-approved', args.approver, note=args.doc)
    save_state(state, REPO_ROOT)
    print(f'Approved document: {args.doc}')
    return 0


def cmd_skip(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    _phase_by_id(gate, manifest, args.phase)
    record_skip(state, args.phase, args.reason, args.approver, args.alternate_source or '')
    add_history(state, f'phase-{args.phase}-skipped', args.approver, note=args.reason)
    save_state(state, REPO_ROOT)
    print(f'Skipped phase {args.phase}')
    return 0


def cmd_validate(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    problems = validate_state(REPO_ROOT, manifest, state, gate)
    if problems:
        print('Validation problems:')
        for problem in problems:
            print(f'  - {problem}')
        return 1
    print('No validation problems found.')
    return 0


def cmd_doctor(args: argparse.Namespace) -> int:
    manifest, state, gate = _load(args)
    problems = validate_state(REPO_ROOT, manifest, state, gate)
    if not problems:
        print('State and filesystem look aligned.')
        return 0
    print('Doctor report:')
    for problem in problems:
        print(f'  - {problem}')
    print('Suggested next step: repair the state file or generate the missing docs, then re-run validate.')
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description='agent-bootstrap-framework orchestrator')
    sub = parser.add_subparsers(dest='command', required=True)

    p_init = sub.add_parser('init', help='create a workspace manifest, state file, and scaffolded workspace')
    p_init.add_argument('--workspace-id')
    p_init.add_argument('--workspace-name')
    p_init.add_argument('--mode', choices=['greenfield', 'brownfield'])
    p_init.add_argument('--work-type', default=None)
    p_init.add_argument('--target-paths', default=None)
    p_init.add_argument('--has-frontend', action=argparse.BooleanOptionalAction, default=None)
    p_init.add_argument('--needs-design-exploration', action=argparse.BooleanOptionalAction, default=None)
    p_init.add_argument('--has-existing-design', action=argparse.BooleanOptionalAction, default=None)
    p_init.add_argument('--risk-tier', type=int)
    p_init.set_defaults(func=cmd_init)

    p_new_workspace = sub.add_parser('new-workspace', help='create a workspace manifest, state file, and scaffolded workspace')
    p_new_workspace.add_argument('--workspace-id', required=True)
    p_new_workspace.add_argument('--workspace-name', required=True)
    p_new_workspace.add_argument('--mode', choices=['greenfield', 'brownfield'], default='greenfield')
    p_new_workspace.add_argument('--work-type', default='frontend-only')
    p_new_workspace.add_argument('--target-paths', default='src/')
    p_new_workspace.add_argument('--has-frontend', action=argparse.BooleanOptionalAction, default=True)
    p_new_workspace.add_argument('--needs-design-exploration', action=argparse.BooleanOptionalAction, default=True)
    p_new_workspace.add_argument('--has-existing-design', action=argparse.BooleanOptionalAction, default=False)
    p_new_workspace.add_argument('--risk-tier', type=int, default=2)
    p_new_workspace.set_defaults(func=cmd_new_workspace)

    for name, func in [
        ('check-doc-chain', cmd_check_doc_chain),
        ('gate-check', cmd_gate_check),
        ('phase-status', cmd_phase_status),
    ]:
        p = sub.add_parser(name)
        p.add_argument('--workspace-id', required=True)
        p.set_defaults(func=func)

    p_new_feature = sub.add_parser('new-feature')
    p_new_feature.set_defaults(func=cmd_new_feature)

    p_list = sub.add_parser('list-workspaces')
    p_list.set_defaults(func=cmd_list_workspaces)

    p_refresh = sub.add_parser('refresh-index')
    p_refresh.set_defaults(func=cmd_refresh_index)

    for name, func in [('status', cmd_status), ('next', cmd_next), ('validate', cmd_validate), ('doctor', cmd_doctor)]:
        p = sub.add_parser(name)
        p.add_argument('--workspace-id', required=True)
        p.set_defaults(func=func)

    p_run = sub.add_parser('run-phase')
    p_run.add_argument('--workspace-id', required=True)
    p_run.add_argument('--phase', required=True)
    p_run.add_argument('--dry-run', action='store_true')
    p_run.set_defaults(func=cmd_run_phase)

    p_phase = sub.add_parser('approve-phase')
    p_phase.add_argument('--workspace-id', required=True)
    p_phase.add_argument('--phase', required=True)
    p_phase.add_argument('--approver', required=True)
    p_phase.set_defaults(func=cmd_approve_phase)

    p_doc = sub.add_parser('approve-doc')
    p_doc.add_argument('--workspace-id', required=True)
    p_doc.add_argument('--doc', required=True)
    p_doc.add_argument('--approver', required=True)
    p_doc.set_defaults(func=cmd_approve_doc)

    p_skip = sub.add_parser('skip')
    p_skip.add_argument('--workspace-id', required=True)
    p_skip.add_argument('--phase', required=True)
    p_skip.add_argument('--reason', required=True)
    p_skip.add_argument('--approver', required=True)
    p_skip.add_argument('--alternate-source')
    p_skip.set_defaults(func=cmd_skip)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == '__main__':
    raise SystemExit(main())
