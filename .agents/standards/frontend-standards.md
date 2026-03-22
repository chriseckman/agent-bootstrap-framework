# Frontend Standards

## Design system first

- Use approved tokens.
- Use approved primitives and components where possible.
- Avoid one-off styles when a shared pattern exists.

## State completeness

Every meaningful UI surface should consider:

- loading
- empty
- error
- permission-restricted
- success
- no-results

## Interaction quality

- keyboard interactions should be supported where relevant
- click targets should be clear
- destructive actions should require confirmation when needed
- visual feedback should be visible

## Layout quality

- avoid overlapping UI
- avoid clipped text
- avoid unstable layouts during loading
- define sticky vs scrolling regions intentionally

## Responsive quality

- define how layout changes by breakpoint
- verify narrow-width overflow
- verify long strings, labels, and table cells
