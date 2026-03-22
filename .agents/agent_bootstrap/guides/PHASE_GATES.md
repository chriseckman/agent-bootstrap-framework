
# Phase Gates

Use this file to decide whether the next stage can begin.

## Gate: discovery complete

Required:

- project brief

Optional but helpful:

- screenshots
- style references
- stack notes

## Gate: planning complete

Required:

- PRD
- UX spec
- UI surface map
- tech spec
- task graph

Questions to ask:

- is the scope clear?
- are the core workflows captured?
- is the screen inventory good enough to design against?
- are technical boundaries described?

## Gate: design complete

Required:

- selected direction summary
- design handoff
- UI spec
- any relevant shared design links captured in `docs/shared/design-system/figma-links.md`

Questions to ask:

- is the chosen direction explicit?
- are the states and interactions described?
- are responsive expectations described?
- is the design system mapping clear?

## Gate: implementation ready

Required:

- approved design handoff
- approved UI spec
- acceptance doc
- task pack in `.agents/task-packs/workspaces/<workspace-id>/active/`

Questions to ask:

- can a coding agent implement this without guessing?
- are file boundaries clear?
- are validations defined?
- are edge states covered?

## Gate: review complete

Required:

- functional checks pass
- visual checks pass
- responsive checks pass
- accessibility checks pass
- lessons learned updated if needed
