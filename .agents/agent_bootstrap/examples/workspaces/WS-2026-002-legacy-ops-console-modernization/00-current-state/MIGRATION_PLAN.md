---
template_id: migration_plan
feature_id: legacy-ops-console-modernization
status: approved
mode: brownfield
review_required: true
framework_version: 1.1.0
---

# Migration Plan: Legacy Ops Console Modernization

## Sequence
1. modernize shell layout wrappers
2. normalize table and filter primitives
3. migrate overview
4. migrate approvals
5. migrate diagnostics

## Rollout notes
- use a route-level flag for the new shell
- retain current route paths
- keep old and new overview pages side by side until validation is complete
