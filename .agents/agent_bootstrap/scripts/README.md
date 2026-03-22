# Bootstrap-Only Helper Scripts

These scripts support framework maintenance, previews, migrations, and reference generation.

They are intentionally kept out of the root `scripts/` directory so the generated project repo stays focused on operational project tooling.

## Included helpers

- `scaffold_seed_workspace.py` renders a workspace scaffold into an arbitrary output root for preview or seeding.
- `migrate_old_layout.py` inspects an older pre-workspace layout and writes a migration report.
- `example_generators.py` exports curated example workspaces into a generated-project-shaped preview.
