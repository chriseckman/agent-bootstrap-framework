
from __future__ import annotations

import shlex
import shutil
import subprocess
from pathlib import Path
from typing import List


def codex_available() -> bool:
    return shutil.which('codex') is not None


def build_exec_command(prompt: str, cwd: Path, output_path: Path | None = None, schema_path: Path | None = None) -> List[str]:
    cmd = ['codex', 'exec', prompt, '--cd', str(cwd)]
    if output_path:
        cmd.extend(['--output-last-message', str(output_path)])
    if schema_path:
        cmd.extend(['--output-schema', str(schema_path)])
    return cmd


def run_codex(prompt: str, cwd: Path, output_path: Path | None = None, schema_path: Path | None = None, dry_run: bool = True) -> int:
    cmd = build_exec_command(prompt=prompt, cwd=cwd, output_path=output_path, schema_path=schema_path)
    if dry_run:
        print('DRY RUN:')
        print(' '.join(shlex.quote(part) for part in cmd))
        return 0
    completed = subprocess.run(cmd, check=False)
    return completed.returncode
