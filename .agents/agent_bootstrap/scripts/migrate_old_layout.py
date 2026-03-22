#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

DEFAULT_DIRS = ['project', 'design', 'frontend', 'examples']


def build_report(repo_root: Path) -> str:
    lines = [
        '# Old Layout Migration Report',
        '',
        f'Repo root: `{repo_root}`',
        '',
        'This report helps migrate older framework layouts into the workspace-based structure.',
        '',
        '## Observed legacy directories',
        '',
    ]
    found = []
    for name in DEFAULT_DIRS:
        path = repo_root / name
        if path.exists():
            found.append(name)
            lines.append(f'- `{name}/` exists')
    if not found:
        lines.append('- No legacy top-level framework directories detected.')
    lines.extend([
        '',
        '## Recommended target structure',
        '',
        '- shared, durable docs -> `docs/shared/`',
        '- initiative-specific docs -> `docs/workspaces/<workspace-id>/`',
        '- generated outputs and reports -> `docs/generated/`',
        '- workspace task packs -> `.agents/task-packs/workspaces/<workspace-id>/`',
        '- bootstrap-only helpers and examples -> `.agents/agent_bootstrap/`',
        '',
        '## Legacy-directory guidance',
        '',
        '- `project/` often contains a mix of shared and initiative-specific docs. Split durable guidance into `docs/shared/` and initiative docs into a workspace.',
        '- `design/` should usually become shared design-system material in `docs/shared/design-system/` plus workspace-specific design docs under `docs/workspaces/<workspace-id>/03-design/`.',
        '- `frontend/` should remain only if it is a real application code directory. Do not keep a framework-owned placeholder `frontend/` folder.',
        '- `examples/` should move under `.agents/agent_bootstrap/examples/` if the content is framework reference material.',
        '',
        '## Suggested migration steps',
        '',
        '1. create or choose a workspace id for the initiative you are migrating',
        '2. move durable docs into `docs/shared/`',
        '3. move initiative-specific docs into `docs/workspaces/<workspace-id>/`',
        '4. move task packs into `.agents/task-packs/workspaces/<workspace-id>/`',
        '5. move bootstrap-only references into `.agents/agent_bootstrap/`',
        '6. update root docs and helper scripts to reference the new paths',
        '',
        '## Important note',
        '',
        'This helper intentionally does not mutate the repo. It generates a report so the migration can be reviewed before changes are applied.',
        '',
    ])
    return '\n'.join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description='Inspect an older framework layout and write a migration report')
    parser.add_argument('--repo-root', default='.', help='Repository root to inspect')
    parser.add_argument('--report-path', default=None, help='Optional output report path')
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    report = build_report(repo_root)
    if args.report_path:
        path = Path(args.report_path).resolve()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(report, encoding='utf-8')
        print(f'Wrote migration report to {path}')
    else:
        print(report)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
