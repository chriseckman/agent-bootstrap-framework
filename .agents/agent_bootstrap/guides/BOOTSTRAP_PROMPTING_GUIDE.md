
# Bootstrap Prompting Guide

Use this guide when you want an agent to create the first-pass planning docs from a short brief.

## Goal

Generate the minimum doc set required to move from idea to structured design work.

## Minimum outputs

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

## Prompt pattern

A strong bootstrap prompt should include:

- workspace or initiative name
- intended users
- business goal
- major workflows
- hard constraints
- stack preferences
- visual or product references if available
- anything explicitly out of scope

## Canonical bootstrap prompt

```text
Read AGENTS.md, docs/workspaces/<workspace-id>/AGENTS.md, and the project brief at docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md.

Bootstrap the planning layer for this workspace.

Create these files as Draft:

- docs/workspaces/<workspace-id>/02-planning/PRD.md
- docs/workspaces/<workspace-id>/02-planning/UX_SPEC.md
- docs/workspaces/<workspace-id>/02-planning/UI_SURFACE_MAP.md
- docs/workspaces/<workspace-id>/02-planning/TECH_SPEC.md
- docs/workspaces/<workspace-id>/02-planning/TASK_GRAPH.md

Rules:

- state assumptions explicitly
- separate requirements from inferred details
- do not jump to code
- do not mark anything Approved
- update docs/workspaces/INDEX.md with links to the new docs
```

## Review prompt

```text
Review the Draft planning docs for workspace <workspace-id>. Identify:

- wrong assumptions
- missing workflows
- unclear technical dependencies
- scope problems
- information architecture problems

Then propose a revised version of each doc without moving into design or code.
```
