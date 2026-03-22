---
status: Approved
doc_type: ADR
owner: Framework
last_updated: 2026-03-21
review_required: false
---

# ADR-004: Human Approval Gate

## Status

Approved

## Context

The framework is designed so agents draft most artifacts, but uncontrolled self-approval would let speculative assumptions become implementation inputs.

## Decision

Agents may draft and revise docs, but only humans may promote docs to `Approved`.

## Consequences

- agent throughput stays high
- product and design intent remain governed
- review points are explicit and auditable

## Alternatives considered

- fully autonomous doc approval
- no explicit status model
- approval by merge only
