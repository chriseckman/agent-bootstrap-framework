---
status: Example
doc_type: Design Handoff
feature_slug: mission-control-admin-ui
feature_title: Mission Control Admin UI
owner: Framework Example
last_updated: 2026-03-21
review_required: false
---

# Design Handoff: Mission Control Admin UI

## Approved source

- Figma frame link: replace with actual link
- prototype link: replace with actual link
- version/date: initial example

## Purpose

Translate the chosen operational admin UI direction into implementation-ready behavior and layout guidance.

## Layout summary

- desktop: persistent left navigation, slim top bar, main content canvas
- tablet: collapsible left navigation, cards stack more aggressively
- mobile: intentionally deferred for full parity in v1, but read-only layouts should degrade without breaking

## Component mapping

- Figma App Shell -> `AppShell`
- Figma Sidebar Navigation -> `SidebarNav`
- Figma Overview Status Card -> `StatusCard`
- Figma Summary Card -> `SummaryCard`
- Figma Filter Row -> `FilterBar`
- Figma Jobs Table -> `DataTable`
- Figma Detail Drawer -> `DetailPanel`
- Figma Confirmation Dialog -> `ConfirmationModal`

## Visual rules

- spacing: use a consistent operational density, with tighter internal spacing inside cards and tables than in marketing-style UIs
- typography: strong page title, clear section headings, readable table density, muted metadata
- density: aim for enterprise admin density, not spacious landing-page density
- borders / elevation: subtle separation, avoid heavy drop shadows
- icons: use icons to reinforce status and navigation, not as decoration

## Interaction notes

- hover: rows and navigation items should show a clear hover affordance
- selection: active navigation and selected rows should remain visually clear
- sticky regions: left nav stays sticky on desktop, filter row may remain sticky on dense pages if needed
- scrolling regions: page canvas scrolls, but avoid nested scroll regions unless needed for dense diagnostic views

## Responsive notes

- sidebar collapses into an accessible toggle on tablet
- overview cards may collapse from multi-column to single-column
- dense tables may reduce columns or permit intentional horizontal scroll with preserved headers

## Edge states

- loading: overview cards and tables use stable skeletons
- empty: explain why there is no data and provide the next best action
- error: preserve shell and show recoverable error modules where possible
- no permission: surface a clear message and disable or hide risky actions
- no results: preserve filters and show a reset affordance

## Accessibility notes

- shell nav and primary actions must be keyboard reachable
- detail drawers and modals should announce themselves and manage focus correctly
- status should not rely on color alone
- table actions need explicit labels

## Open questions

- whether Approvals should use a drawer or a dedicated detail route in the first release
- whether X-Ray starts with a simplified event list before a richer diagnostic model exists
