# Skill: Bootstrap Project

Use this skill to generate the first-pass planning docs for a new workspace from a short brief.

## Trigger

Use when a workspace has a brief but does not yet have a full planning doc set.

## Read first

- `AGENTS.md`
- `docs/workspaces/<workspace-id>/AGENTS.md`
- `docs/workspaces/INDEX.md`
- `docs/workspaces/<workspace-id>/01-brief/PROJECT_BRIEF.md`
- `.agents/agent-bootstrap/guides/BOOTSTRAP_PROMPTING_GUIDE.md`

## Required outputs

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

## Instructions

1. Extract explicit goals, users, constraints, and non-goals from the brief.
2. Identify any assumptions and label them clearly.
3. Generate the planning docs in repo format.
4. Mark every generated file as `Draft`.
5. Update `docs/workspaces/INDEX.md` with the new file paths.
6. Stop after the planning layer and wait for review.

## Quality bar

The docs should be concrete enough that a human can review them in one pass and either approve them or redirect them without needing a new discovery session.
