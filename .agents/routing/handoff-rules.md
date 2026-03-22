# Handoff Rules

The framework uses explicit handoffs between phases so that agents do not treat exploratory output as approved truth.

## Status model

Each major document should carry status metadata:

- `Draft`
- `Approved`
- `Deprecated`
- `Example`

Only humans should switch a doc to `Approved`.

## Standard handoffs

### Handoff: brief to planning

A short project brief is expanded into:

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

### Handoff: planning to design

Approved planning docs are transformed into:

- Stitch prompts
- selected direction summary
- design handoff
- UI spec

### Handoff: design to build

Approved design handoff and UI spec are transformed into:

- acceptance tests
- task pack
- implementation-ready scope

### Handoff: build to review

Implementation is checked against:

- task pack
- acceptance tests
- design handoff
- repo standards

### Handoff: review to learnings

Findings are written back to:

- lessons learned
- ADRs if durable
- corrected specs

## Required cross-links

Every workspace should be cross-linked from `docs/workspaces/INDEX.md` and should point to:

- project brief
- PRD
- UX spec
- UI surface map
- UI spec
- tech spec
- task graph
- acceptance doc
- design handoff
- task pack

## Prohibited handoffs

Do not allow:

- raw project brief to implementation
- raw Stitch exploration to implementation
- unapproved design handoff to implementation
- task pack without acceptance criteria to implementation
