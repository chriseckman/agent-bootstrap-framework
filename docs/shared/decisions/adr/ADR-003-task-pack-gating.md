---
status: Approved
doc_type: ADR
owner: Framework
last_updated: 2026-03-21
review_required: false
---

# ADR-003: Task Pack Gating

## Status

Approved

## Context

Frontend work becomes inconsistent when agents are allowed to implement broad features from loosely-scoped prompts.

## Decision

Implementation work must run through a task pack that defines objective, allowed files, constraints, validation commands, and definition of done. Only task packs in `.agents/task-packs/active/` should be implemented.

## Consequences

- smaller diffs
- clearer reviews
- better alignment between docs and code

## Alternatives considered

- long freeform prompts
- issue-only implementation
- branch-level work with no bounded execution contract
