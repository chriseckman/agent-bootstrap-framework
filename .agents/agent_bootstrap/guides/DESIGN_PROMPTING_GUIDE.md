# Design Prompting Guide

Use this guide after the planning docs are approved and you want the agent to generate strong frontend design prompts for Stitch or to prepare a design handoff.

## When to use design prompting

Use design prompting only when:

- the screen list is known
- the workflows are known
- the information hierarchy is known
- major constraints are known
- style direction is constrained enough to avoid generic output

Do **not** start with pure visual prompting before those are defined.

## Prompt anatomy

A strong design prompt should include:

1. product context
2. user type
3. workflow being supported
4. route or screen family
5. information hierarchy
6. desired layout density
7. component types
8. states to show
9. responsive expectations
10. visual tone
11. explicit anti-goals

## Canonical design prompt structure

```text
Design a <screen type> for <user type> in a <product type>.

Context:
- product goal:
- primary task:
- supporting tasks:
- required data:
- required states:

Layout:
- desktop behavior:
- tablet behavior:
- mobile behavior:
- navigation model:
- sticky vs scrolling regions:

Components:
- tables / cards / filters / side panels / modals / charts:
- status indicators:
- action groups:

Tone:
- enterprise
- dense but readable
- operational
- trustworthy
- not marketing-like
- not playful

Avoid:
- dribbble-style concept layouts
- oversized hero regions
- glassmorphism
- vague placeholder content
```

## Prompt examples to generate

For each feature, consider creating:

- one design-system direction prompt
- one prompt per major screen family
- one prompt focused on edge states
- one prompt focused on responsive behavior

## Stitch usage pattern

Recommended flow:

1. create 1 to 3 prompts for first-pass directions
2. review options
3. choose one direction
4. record the chosen direction in `docs/workspaces/<workspace-id>/03-design/stitch/selected-directions/`
5. harden it in Figma
6. write `docs/workspaces/<workspace-id>/04-build-handoff/DESIGN_HANDOFF.md`
7. update `docs/workspaces/<workspace-id>/04-build-handoff/UI_SPEC.md`

## Guardrail

Exploratory output should never be the only frontend input. Always convert it into a text-based handoff doc.
