
# Codex Short Prompts

These prompt patterns are designed for repos that already have `AGENTS.md`, local `AGENTS.md`, task packs, skills, and structured docs.

## Bootstrap planning docs

```text
Bootstrap the planning layer for docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md.

Create the draft PRD, UX spec, UI surface map, tech spec, and task graph.

Update docs/workspaces/INDEX.md.
```

## Review planning docs

```text
Review the draft planning docs for workspace <workspace-id>.

List wrong assumptions, missing workflows, and scope gaps.

Then revise the docs.
```

## Generate design prompts

```text
Using the approved planning docs for workspace <workspace-id>, create a small set of high-quality Stitch prompts and a selected-direction draft.

Do not move into implementation.
```

## Create handoff docs

```text
Using the selected design direction for workspace <workspace-id>, write the design handoff, UI spec, and acceptance draft.

Keep everything in Draft status.
```

## Create task pack

```text
Create a task pack for workspace <workspace-id> based on the approved handoff, UI spec, and acceptance doc.

Scope it to the smallest useful slice.
```

## Implement a slice

```text
Use the active task pack for workspace <workspace-id> and implement milestone 1 only.

Follow the allowed file list and validation commands.
```

## QA pass

```text
Run a QA pass for workspace <workspace-id> against the task pack, acceptance doc, and design handoff.

List mismatches and update lessons learned if needed.
```
