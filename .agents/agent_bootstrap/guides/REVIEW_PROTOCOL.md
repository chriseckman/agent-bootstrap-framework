# Review Protocol

The framework is optimized for **agent completion followed by human review**, not for constant interruption.

## Default review style

### Planning review

Review after the full planning doc set is drafted.

### Design review

Review after the agent has created:

- Stitch prompt set
- selected direction summary
- handoff draft
- UI spec draft

### Build review

Review after the agent has implemented the bounded task pack and run validation.

## Review questions by stage

### Planning review

- Is the scope right?
- Did the agent invent requirements?
- Are the users and workflows correct?
- Is the screen inventory sensible?
- Are there hidden technical risks?

### Design review

- Does the layout support the workflow?
- Is the hierarchy correct?
- Are edge states present?
- Is the design too generic?
- Does it align with the design system?

### Build review

- Does the feature match acceptance?
- Are the states implemented?
- Is the layout responsive?
- Are accessibility basics intact?
- Did the agent update docs when needed?

## Review output format

For each review, record:

- approved
- changes required
- blocked
- open questions
- follow-up work

## Rule

Prefer one decisive review pass per phase over many micro-corrections during drafting.
