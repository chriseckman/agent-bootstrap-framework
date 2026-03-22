---
status: Example
doc_type: Stitch Prompt
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Stitch Prompt: Mission Control Admin UI v1

## Goal

Generate an early UI direction for an operational admin surface.

## Prompt

Design a production-oriented enterprise admin interface for **Mission Control Admin UI**.

Context:

- product goal: help operators, approvers, and platform engineers monitor and inspect autonomous software runs
- primary user: operator
- primary task: understand overall system health and jump quickly into problems
- supporting tasks: inspect jobs, review approvals, check governance violations, inspect diagnostics
- core data to show: health summaries, recent run state, pending approvals, recent failures, policy issues
- required states: loading, empty, degraded, success, no permission

Layout:

- desktop: persistent left navigation, top bar, summary cards, dense data regions
- tablet: collapsible navigation and stacked cards
- mobile: do not optimize as a primary target, but avoid impossible layouts
- navigation: Overview, Jobs, Approvals, Governance, X-Ray
- sticky vs scrolling regions: sticky nav on desktop, main content scrolls

Components:

- cards
- summary metrics
- status badges
- tables
- filters
- side panels
- confirmation dialogs

Tone:

- enterprise
- dense but readable
- operational
- trustworthy
- not marketing-like
- not playful

Avoid:

- dribbble-style concept layouts
- giant hero sections
- glassmorphism
- vague placeholder content
- chat-first composition

## Notes

Use this as a starting point only. The selected direction must be captured separately.
