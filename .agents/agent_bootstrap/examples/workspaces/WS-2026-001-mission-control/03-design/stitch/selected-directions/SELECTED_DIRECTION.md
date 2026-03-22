---
status: Example
doc_type: Selected Direction
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Selected Direction: Mission Control Admin UI

## Direction chosen

Choose the direction built around a persistent left navigation shell, a slim operational top bar, dense overview cards, and table-first detail views for jobs, approvals, and governance.

## Why it was chosen

- it supports fast triage better than more decorative alternatives
- it aligns with the product's enterprise and operational tone
- it scales naturally into jobs, approvals, governance, and diagnostics
- it can map cleanly to a reusable component system

## What must be hardened before implementation

- final spacing and token mapping
- exact treatment of tablet collapse behavior
- whether approvals use a drawer or dedicated detail route
- simplified first version of the X-Ray diagnostics view
- final Figma frames and prototype links

## Rejected options

- a more spacious dashboard with oversized cards and low information density
- a chat-like inspection layout that blurred navigation and diagnostics
- a highly visual concept direction that prioritized polish over operability

## Open questions

- how much diagnostic depth belongs in v1
- whether job detail and diagnostics should share a split-view pattern
- which overview widgets should be interactive vs informational only
