# Workflow: Frontend Implementation

## Goal

Implement a bounded frontend slice from approved documents.

## Required inputs

- active task pack
- acceptance doc
- approved design handoff
- approved UI spec
- relevant tech spec
- nearest code-area `AGENTS.md` inside the target path, if present

## Process

1. Read the task pack and allowed file list.
2. Inspect existing component and route structure.
3. Reuse approved components before creating new ones.
4. Implement the smallest complete vertical slice.
5. Add or update tests.
6. Run validation commands from the task pack.
7. Update learnings if ambiguities were discovered.

## Output

- code
- tests
- implementation notes
- updated docs where required

## Do not

- expand scope outside the task pack
- redesign the feature while coding
- create ad hoc tokens or patterns when approved ones exist
