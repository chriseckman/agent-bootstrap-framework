# Testing Policy

## Required layers

- unit tests for isolated logic and component behavior
- integration tests for assembled route and data interactions
- end-to-end tests for critical paths and high-risk flows

## Critical path rule

If a path is listed in `CRITICAL_PATHS.md`, provide automated E2E coverage unless the skip policy records an approved exception.

## Review rule

Task packs must state what tests will be added or updated. Acceptance docs and test strategies must stay aligned.
