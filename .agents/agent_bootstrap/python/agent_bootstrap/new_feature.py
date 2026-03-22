
#!/usr/bin/env python3
from __future__ import annotations


def run_new_feature() -> int:
    print('This scaffold now uses workspace-based runs. Use `python scripts/orchestrator.py new-workspace ...` instead.')
    return 0


if __name__ == '__main__':
    raise SystemExit(run_new_feature())
