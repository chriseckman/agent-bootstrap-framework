# Agent Map

This file defines the main roles in the framework and what each role is expected to produce.

## Bootstrap agent

### Use when

A project or feature has only a short brief and needs first-pass planning docs.

### Inputs

- project brief
- existing repo standards
- stack constraints
- example products or references if available

### Outputs

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

## Product agent

### Use when

Business scope, goals, users, or non-goals need to be formalized.

### Outputs

- PRD
- roadmap updates
- success metrics
- scope clarifications

## UX agent

### Use when

Task flows, edge states, roles, or navigation need to be defined.

### Outputs

- UX spec
- journey docs
- flow docs
- edge-case matrix

## Design exploration agent

### Use when

Planning docs are approved and the team needs UI directions.

### Outputs

- Stitch prompts
- design option summaries
- selected direction notes

## Design-to-code agent

### Use when

A design direction has been selected and needs to be hardened into buildable artifacts.

### Outputs

- design handoff
- UI spec
- component mapping
- acceptance draft

## Frontend implementation agent

### Use when

Approved handoff, acceptance criteria, and a task pack exist.

### Outputs

- code
- tests
- implementation notes
- doc updates

## QA agent

### Use when

A feature or slice has been implemented and must be checked against the contract.

### Outputs

- QA notes
- mismatch list
- follow-up tasks
- lessons learned entries

## Doc sync agent

### Use when

Implementation decisions or review findings must be propagated back into the repo docs.

### Outputs

- updated specs
- lessons learned
- ADR drafts
- cleaned index links
