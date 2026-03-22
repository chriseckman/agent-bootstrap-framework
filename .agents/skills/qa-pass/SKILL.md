# Skill: QA Pass

Use this skill after implementation to compare the result to the documented contract.

## Inputs

- task pack
- acceptance doc
- design handoff
- UI spec
- changed code and tests

## Output

- pass/fail notes by scenario
- mismatch list
- suggested follow-up work
- lessons learned entries

## Instructions

1. Evaluate the implementation against each acceptance scenario.
2. Check key visual states and responsive behavior.
3. Check accessibility expectations.
4. Confirm test coverage for changed behavior.
5. Record defects clearly and point to the source doc.

## Guardrail

If the code and docs disagree, say which one is wrong instead of blending them together.
