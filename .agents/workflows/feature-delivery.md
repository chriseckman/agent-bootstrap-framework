# Workflow: Feature Delivery

## Goal

Provide the canonical path from idea to shipped feature.

## Stages

### Stage 0: Brief

Human provides:

- feature intent
- user type
- business goal
- constraints
- stack preferences

### Stage 1: Planning

Agent drafts:

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

### Stage 2: Planning review

Human corrects:

- scope
- priorities
- incorrect assumptions
- missing workflows
- technical constraints

### Stage 3: Design exploration

Agent produces:

- Stitch prompts
- design option summaries
- selected direction notes

### Stage 4: Design hardening

Agent or designer produces:

- design handoff
- UI spec
- component mapping
- acceptance draft

### Stage 5: Execution

Agent implements from:

- approved docs
- active task pack
- local `AGENTS.md`
- repo standards

### Stage 6: Review

Agent or human runs:

- QA checks
- visual review
- responsive review
- accessibility review

### Stage 7: Learnings

Update:

- lessons learned
- ADRs if needed
- specs if drift was found

## Rules

- Do not skip directly from brief to code.
- Do not let exploratory design become implementation input without hardening.
- Do not implement without a task pack.
