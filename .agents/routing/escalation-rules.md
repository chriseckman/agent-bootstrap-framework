# Escalation Rules

The framework is designed to minimize back-and-forth prompts while still controlling risk.

## Default behavior

If a missing detail is low risk and the likely answer can be inferred safely, proceed and record the assumption in the relevant doc.

## Escalate to a human when

- the missing information changes product scope
- the missing information affects user trust or data safety
- the design direction is materially ambiguous
- backend contracts are unknown and the frontend cannot model around them
- acceptance criteria conflict with the design handoff
- two approved docs disagree and the precedence order does not resolve the issue

## When not to escalate

Do not stop the workflow just because:

- copy is incomplete
- a placeholder label can be used temporarily
- an example API payload must be invented for mocks
- low-risk implementation details are not spelled out
- a design option needs annotation rather than a decision

## Required escalation format

When escalation is necessary, write:

1. what is blocked
2. which files were consulted
3. what assumption options exist
4. which option you recommend
5. what downstream work is affected

## Assumption logging

When proceeding with an assumption, record it in one of:

- the feature doc's `Assumptions` section
- the task pack's `Open questions / assumptions`
- `docs/shared/decisions/lessons-learned.md`

The goal is not zero assumptions. The goal is controlled assumptions.
