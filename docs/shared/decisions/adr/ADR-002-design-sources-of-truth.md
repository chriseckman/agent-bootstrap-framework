---
status: Approved
doc_type: ADR
owner: Framework
last_updated: 2026-03-21
review_required: false
---

# ADR-002: Design Sources of Truth

## Status

Approved

## Context

The team wants a repeatable approach for agent-based frontend development that balances speed and control.

## Decision

Use Stitch for exploration, Figma for approved visual source of truth, and markdown design handoff for implementation input.

## Consequences

- early UI ideation is fast
- approved design intent is formalized before coding
- implementation agents do not have to infer behavior from raw mockups

## Alternatives considered

- use Stitch as the only design source
- use Figma without structured markdown handoff
- code directly from prompts with no design layer
