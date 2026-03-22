# Skill: Doc Sync

Use this skill to reconcile docs after review or implementation.

## Trigger

Use when:

- implementation resolved ambiguity
- review found drift
- an assumption was proven wrong
- a durable decision needs to be recorded

## Outputs

- updated specs
- updated lessons learned
- ADR draft if needed
- refreshed project index links

## Instructions

1. Identify the smallest set of docs that must change.
2. Preserve approval history where possible.
3. Update cross-links in `docs/workspaces/INDEX.md` if files moved.
4. Record why the doc changed, not just what changed.

## Guardrail

Do not silently overwrite approved intent. If an approved doc must change materially, mark the change and explain it.
