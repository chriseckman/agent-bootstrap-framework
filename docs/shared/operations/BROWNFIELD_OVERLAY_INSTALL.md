
# Brownfield Overlay Install

For brownfield work, do not create a second repo just to hold the framework unless you have a strong reason.

## Preferred modes

### Embedded mode

Install the scaffold at the repo root when the whole repo is in scope.

### Subproject mode

Install the scaffold at a subproject root when only one app or package is in scope.

Example:

```text
monorepo/
  apps/
    admin/
      AGENTS.md
      .codex/
      .agents/
      docs/
      src/
      tests/
```

## Why this is recommended

Codex discovers root-to-leaf `AGENTS.md`, `.agents/skills/`, and project config relative to the actual working tree. Keeping the framework adjacent to the code it governs preserves that behavior and makes reviews easier.
