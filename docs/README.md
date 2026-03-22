
# Docs

The documentation model is split into:

- `shared/` for durable, cross-workspace guidance
- `workspaces/` for initiative-specific artifacts
- `generated/` for previews, phase-run outputs, and machine-generated artifacts
- `archive/` for retired or frozen work

## Rule of thumb

If a document should remain relevant across multiple initiatives, keep it in `shared/`.

If a document is specific to one feature, migration stream, or delivery pass, keep it in `workspaces/<workspace-id>/`.
