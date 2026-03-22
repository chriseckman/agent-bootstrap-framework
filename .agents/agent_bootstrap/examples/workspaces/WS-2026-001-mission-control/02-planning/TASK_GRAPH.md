---
status: Example
doc_type: Task Graph
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Task Graph: Mission Control Admin UI

## Goal

Deliver an operational admin UI that allows users to monitor runs, review approvals, inspect policy issues, and diagnose failures.

## Workstreams

- planning
- design
- frontend shell
- jobs
- approvals
- governance
- diagnostics
- QA
- docs

## Recommended slices

### Slice 1: Shell and Overview

- objective: establish the app shell, navigation, and overview route
- dependencies: approved shell handoff
- outputs: layout, nav, overview placeholders, tests
- owner type: frontend

### Slice 2: Jobs list

- objective: browse and filter jobs
- dependencies: jobs data contract, reusable table
- outputs: jobs page, filters, no-results state
- owner type: frontend

### Slice 3: Job detail and diagnostics entry

- objective: inspect a job and jump to diagnostics
- dependencies: detail pattern, detail data contract
- outputs: job detail page, route handling
- owner type: frontend

### Slice 4: Approvals queue

- objective: review and process pending items
- dependencies: approval data contract, confirmation pattern
- outputs: approvals queue and actions
- owner type: frontend

### Slice 5: Governance summary

- objective: show policy issues and severity breakdown
- dependencies: governance endpoint
- outputs: governance route and table
- owner type: frontend

## Critical path

shell -> overview -> jobs -> approvals

## Risks

- diagnostics may expand scope quickly
- backend contracts may delay realistic data binding
- permission rules can add branching complexity

## Suggested first implementation slice

Slice 1: Shell and Overview
