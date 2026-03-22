---
status: Example
doc_type: UI Spec
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# UI Spec: Mission Control Admin UI

## Purpose

Provide a production-oriented admin UI for inspecting operational health, recent jobs, approvals, policy issues, and diagnostics.

## Routes

- `/overview`
- `/jobs`
- `/jobs/:jobId`
- `/approvals`
- `/governance`
- `/xray`

## Layout rules

- desktop: left nav + top bar + main content area
- tablet: collapsible nav, content regions stack more aggressively
- mobile: explicitly deferred in v1 except for basic read-only access

## Screen details

### Overview

- cards for overall system health, active jobs, pending approvals, and recent failures
- recent activity list or compact table
- quick links into Jobs and Approvals

### Jobs

- filter row at the top
- main data table with status, environment, age, owner, and error summary
- row click opens Job Detail page

### Job Detail

- summary header
- status timeline or event stream
- key metadata
- recent error section
- links into X-Ray or related runs

### Approvals

- queue table
- detail drawer or detail panel
- approve / reject actions with confirmation where needed

### Governance

- summary cards
- policy violations table
- severity filters

### X-Ray

- searchable and filterable diagnostic view
- support for error list, trace-style details, or event feed
- may start simplified

## Component inventory

- AppShell
- SidebarNav
- PageHeader
- StatusCard
- SummaryCard
- FilterBar
- DataTable
- DetailPanel
- ConfirmationModal
- StatusBadge
- EmptyState
- ErrorState

## State matrix

- loading: cards and tables use stable skeletons
- empty: Overview and Approvals show explicit empty messaging
- error: page-level and module-level error states are both possible
- permission restricted: actions disable or hide as appropriate
- no results: tables preserve filters and show reset affordance

## Interaction rules

- navigation should preserve current route state
- destructive actions require confirmation
- filters should be visible and reversible
- row-level actions should be labeled and keyboard reachable

## Responsive behavior

- sidebar collapses on tablet widths
- cards may stack to one column on narrow screens
- wide tables may need controlled horizontal behavior or reduced columns

## Accessibility rules

- visible focus in shell navigation and tables
- clear labels for filters and actions
- detail drawers or dialogs should be announced
- status color should not be the only signal

## Data dependencies

- overview summary data
- jobs list
- job detail
- approvals queue
- governance issues
- diagnostics feed

## Analytics hooks

- open_job_detail
- approval_submit
- diagnostics_filter_change

## Open questions

- exact shape of diagnostics view
- whether approvals use a drawer or dedicated detail route
