---
status: Example
doc_type: UX Spec
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# UX Spec: Mission Control Admin UI

## Users

- operator
- approver
- platform engineer

## Entry points

- default landing page is Overview
- direct links from alerts may open Jobs or X-Ray
- approval requests may deep-link into Approvals

## Navigation model

Primary left navigation:

- Overview
- Jobs
- Approvals
- Governance
- X-Ray
- Settings

Secondary in-page navigation is allowed for complex screens but should not replace the primary shell.

## Primary journeys

### Operator triage

1. lands on Overview
2. sees system health and recent anomalies
3. drills into a problematic job
4. checks diagnostics
5. decides whether escalation is needed

### Approval workflow

1. lands on Approvals
2. scans pending items
3. opens item details
4. reviews context and risk
5. approves or rejects

### Platform investigation

1. lands on Jobs or X-Ray
2. filters by environment, state, or severity
3. inspects error and dependency context
4. identifies likely root cause
5. captures next action

## Happy path

The system is healthy, pending approvals are few, and recent jobs are mostly successful. The user can verify status quickly and move on.

## Edge cases

- no jobs yet
- no pending approvals
- diagnostics unavailable
- partial backend outage
- permission-restricted view
- stale data warning

## States

- loading
- empty
- error
- permission restricted
- no results
- success

## Accessibility expectations

- keyboard reachability for navigation and actions
- visible focus
- labels for filters, tables, and drawers
- errors announced where appropriate

## Open questions

- how much diagnostic detail belongs in the first release
- whether governance needs its own detail pages immediately
