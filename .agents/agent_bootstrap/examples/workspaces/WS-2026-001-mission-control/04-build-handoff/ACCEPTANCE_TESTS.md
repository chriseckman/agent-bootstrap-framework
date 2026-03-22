---
status: Example
doc_type: Acceptance Tests
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Acceptance Tests: Mission Control Admin UI

## Scenario 1: shell navigation renders

- Given: a signed-in user with read access
- When: the user opens the admin UI
- Then: the shell renders navigation items for Overview, Jobs, Approvals, Governance, and X-Ray

## Scenario 2: overview loading state renders

- Given: overview data is still loading
- When: the user lands on Overview
- Then: stable loading placeholders render without collapsing the layout

## Scenario 3: overview empty state renders

- Given: the system has no runs yet
- When: the user lands on Overview
- Then: empty states explain the situation and suggest the next best action

## Scenario 4: approvals count is visible

- Given: there are pending approvals
- When: the user lands on Overview
- Then: the interface clearly surfaces the pending count and provides a path to Approvals

## Visual checks

- sidebar labels are readable
- cards align cleanly
- no clipped labels in the shell or overview cards

## Accessibility checks

- shell nav is keyboard reachable
- focus is visible
- primary actions are labeled
- empty and error states use meaningful text

## Responsive checks

- desktop passes
- tablet keeps navigation reachable and content readable

## Notes

This example acceptance doc covers only the first shell slice, not the entire product.
