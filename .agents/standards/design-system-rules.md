# Design System Rules

## Tool roles

- Stitch is for exploration.
- Figma is for approved visual source of truth.
- Markdown handoff is for implementation input.

## Rule of record

If the design file and the handoff doc disagree, the handoff doc must be updated or the discrepancy must be resolved before implementation.

## Component policy

- prefer composition over bespoke containers
- document any genuinely new component
- keep names aligned between design and code where practical

## Token policy

- use semantic names over hardcoded values
- document token roles in `docs/shared/design-system/tokens.md`
- avoid token drift between design and code

## State policy

Each design handoff should explicitly describe:

- loading
- empty
- error
- selection
- disabled
- destructive confirmation if applicable
