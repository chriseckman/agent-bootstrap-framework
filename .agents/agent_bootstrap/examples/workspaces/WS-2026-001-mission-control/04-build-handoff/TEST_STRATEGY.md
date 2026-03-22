---
template_id: test_strategy
feature_id: mission-control-admin-ui
status: approved
mode: greenfield
review_required: true
framework_version: 1.1.0
---

# Test Strategy: Mission Control Admin UI

## Feature summary
A desktop-first operations UI for reviewing jobs, approvals, diagnostics, governance, and activity.

## Risk level
Tier 2. It changes operator-facing behavior and includes an approval workflow.

## Critical paths
- sign in and land on overview
- open approval queue item
- approve or reject the item
- confirm diagnostics and state updates

## Unit scope
- job status formatting
- approval action gating
- run health badge logic

## Integration scope
- overview widgets with mocked data
- approval panel interactions
- governance table filters

## E2E scope
- approval path end to end
- navigation from overview to diagnostics and back

## Exclusions
- deep observability drill-down can remain manual in the first milestone if recorded in the task pack

## Environment and fixtures
Use seeded operator, approver, and read-only users plus deterministic run records.
