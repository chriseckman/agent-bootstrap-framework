---
status: Example
doc_type: PRD
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# PRD: Mission Control Admin UI

## Problem statement

Operational teams need a unified interface to monitor autonomous software activity, understand run state, approve sensitive actions, and inspect failures without bouncing across logs, alerting tools, and ad hoc admin views.

## Users and roles

- **Operator**: monitors current state, triages issues, inspects recent runs
- **Approver**: reviews pending actions and authorizes or rejects them
- **Platform engineer**: investigates errors, examines diagnostics, tunes governance settings

## Goals

- provide a single operational overview
- reduce time to detect and understand unhealthy runs
- make pending approvals explicit and actionable
- expose useful diagnostics without overwhelming less-technical users

## Non-goals

- building the full backend control plane
- building a conversational assistant UI
- replacing every log and observability tool

## Primary use cases

1. view overall system health and recent run status
2. open a run and inspect key details
3. approve or reject pending actions
4. view policy or governance violations
5. diagnose why a run failed or stalled

## Success metrics

- operators can identify unhealthy states quickly
- approvers can process pending actions with confidence
- platform engineers can reach the right diagnostic context with fewer clicks

## Scope

### In scope

- admin navigation shell
- overview page
- jobs list and job detail
- approvals queue
- governance summary
- diagnostics / X-Ray view

### Out of scope

- backend workflow engine implementation
- full audit export pipeline
- mobile-first optimization

## Assumptions

- backend APIs may be incomplete during early implementation
- mock data may be needed for initial slices
- desktop usage is the dominant mode

## Risks

- diagnostics may become too dense for first-time users
- approval workflows may depend on backend contracts not yet finalized
- screen density may create responsiveness challenges

## Rollout notes

Start with a shell and overview slice, then add jobs, approvals, governance, and diagnostics in that order.
