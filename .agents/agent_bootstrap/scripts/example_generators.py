#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
EXAMPLES_ROOT = REPO_ROOT / '.agents' / 'agent_bootstrap' / 'examples' / 'workspaces'


def export_example(source_workspace: Path, output_root: Path) -> None:
    workspace_id = source_workspace.name
    docs_target = output_root / 'docs' / 'workspaces' / workspace_id
    taskpack_target = output_root / '.agents' / 'task-packs' / 'workspaces' / workspace_id
    if docs_target.exists():
        shutil.rmtree(docs_target)
    docs_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source_workspace, docs_target)

    nested_taskpacks = docs_target / 'task-packs'
    if nested_taskpacks.exists():
        if taskpack_target.exists():
            shutil.rmtree(taskpack_target)
        taskpack_target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(nested_taskpacks, taskpack_target)
        shutil.rmtree(nested_taskpacks)


def main() -> int:
    parser = argparse.ArgumentParser(description='Export curated example workspaces into a generated-project-shaped preview')
    parser.add_argument('--output-root', required=True, help='Destination root for the exported preview')
    parser.add_argument('--workspace-id', action='append', dest='workspace_ids', default=[], help='Optional workspace id(s) to export. Repeat for multiple values.')
    args = parser.parse_args()

    output_root = Path(args.output_root).resolve()
    selected = set(args.workspace_ids)
    sources = sorted([p for p in EXAMPLES_ROOT.iterdir() if p.is_dir()])
    if selected:
        sources = [p for p in sources if p.name in selected]
    if not sources:
        raise SystemExit('No matching example workspaces found.')

    for source in sources:
        export_example(source, output_root)
        print(f'Exported example: {source.name}')

    print(f'Preview root: {output_root}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
