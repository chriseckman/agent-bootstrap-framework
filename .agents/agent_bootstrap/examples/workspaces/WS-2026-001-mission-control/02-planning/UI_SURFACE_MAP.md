---
status: Example
doc_type: UI Surface Map
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# UI Surface Map: Mission Control Admin UI

## Screen inventory

- Overview
- Jobs
- Job Detail
- Approvals
- Governance
- X-Ray
- Settings

## Routes

- `/overview`
- `/jobs`
- `/jobs/:jobId`
- `/approvals`
- `/governance`
- `/xray`
- `/settings`

## Navigation structure

Primary shell navigation is persistent on desktop and collapsible on smaller widths.

## Screen summaries

### Overview

- purpose: high-level system status and recent anomalies
- primary actions: inspect jobs, open approvals, jump to diagnostics
- supporting actions: filter time horizon
- key data: status cards, recent runs, pending approvals count
- key states: loading, empty, degraded, healthy

### Jobs

- purpose: browse and filter recent and active jobs
- primary actions: filter, sort, open job detail
- supporting actions: retry or inspect if permissions allow
- key data: state, environment, age, owner, last error
- key states: loading, no results, partial data

### Approvals

- purpose: process pending decisions
- primary actions: approve, reject, inspect
- supporting actions: sort, filter by policy or owner
- key data: request summary, risk info, request age
- key states: loading, empty queue, error

### Governance

- purpose: summarize policy health and violations
- primary actions: inspect policy issues
- supporting actions: filter severity
- key data: policy counts, violation summaries
- key states: healthy, warning, error

### X-Ray

- purpose: inspect diagnostics, events, traces, and failure context
- primary actions: filter, search, compare runs
- supporting actions: copy diagnostic details
- key data: errors, spans, run events, dependencies
- key states: empty, partial availability, error

## Shared shells and primitives

- app shell
- top bar
- left navigation
- cards
- tables
- filters
- side panels / drawers
- confirmation modals
- status badges

## Responsive notes

Desktop is the primary design target. Tablet should remain functional with collapsible navigation and stacked layouts where needed.

## Open questions

- whether Job Detail lives as a page, drawer, or both in version one
- whether X-Ray starts as a simplified view
