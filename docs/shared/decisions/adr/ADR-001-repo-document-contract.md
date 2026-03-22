---
status: Approved
doc_type: ADR
owner: Framework
last_updated: 2026-03-21
review_required: false
---

# ADR-001: Repo Document Contract

## Status

Approved

## Context

Agent-based workflows drift when implementation is driven by chat history or scattered notes instead of stable repo artifacts.

## Decision

The repository will use a structured document contract with briefs, PRDs, UX specs, UI surface maps, UI specs, tech specs, task graphs, design handoffs, acceptance docs, and task packs.

## Consequences

- work becomes more repeatable
- agents can run with shorter prompts
- teams must maintain the docs as real source of truth

## Alternatives considered

- prompt-only workflow
- freeform issue-driven workflow
- design-file-only handoff
