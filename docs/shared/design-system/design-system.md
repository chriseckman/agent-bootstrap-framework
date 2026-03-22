# Design System

This file defines the starter visual contract for new projects using the framework.

## Design goals

- operational
- trustworthy
- dense but readable
- production-oriented
- reusable rather than one-off
- accessible by default

## Layout principles

- prioritize information hierarchy over decoration
- keep shell, page header, filters, and data regions visually distinct
- decide sticky vs scrolling regions intentionally
- avoid surprise overflow and cramped interactions
- make empty and error states part of the system, not afterthoughts

## Typography

Use a clear hierarchy with:

- page titles
- section headers
- body text
- secondary metadata
- labels and microcopy

Avoid using typography as decoration. Use it to clarify structure and actionability.

## Spacing

- use a consistent spacing scale
- reserve denser spacing for operational data surfaces
- use larger spacing for primary section boundaries
- avoid ad hoc pixel values outside the token system

## Surfaces

- cards for summary and compact status
- tables for high-density operational data
- drawers or side panels for detail inspection when appropriate
- modals for confirmation, not general browsing

## Color roles

Use semantic roles instead of hardcoded colors:

- background
- surface
- surface-muted
- border
- text-primary
- text-secondary
- success
- warning
- danger
- info
- focus

## Component inventory

Starter component set:

- AppShell
- SidebarNav
- TopBar
- PageHeader
- StatusCard
- SummaryCard
- FilterBar
- DataTable
- DetailPanel
- EmptyState
- ErrorState
- ConfirmationModal
- StatusBadge

## Interaction patterns

- destructive actions should confirm when risk is non-trivial
- keyboard access is required for primary interactions
- filters should be visible, reversible, and persistent when useful
- focus should remain visible through drawers, dialogs, and tables

## Accessibility

- do not rely on color alone
- preserve focus indicators
- prefer semantic labels over placeholder-only controls
- design loading and error states that remain understandable to assistive technologies

## Handoff expectations

Any implementation-ready design should produce:

- selected direction summary
- Figma links
- design handoff doc
- updated UI spec
- acceptance criteria
