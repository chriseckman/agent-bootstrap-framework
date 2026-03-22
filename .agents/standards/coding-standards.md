# Coding Standards

These are repo-level defaults. Project-specific rules may tighten them.

## General

- Prefer small, readable changes over clever changes.
- Keep behavior changes scoped to the requested slice.
- Reuse existing abstractions when they are a good fit.
- Do not introduce framework-level patterns casually.

## Change discipline

- Avoid unrelated cleanup in the same diff.
- Avoid hidden behavior changes.
- Preserve backward compatibility unless the task pack says otherwise.

## Error handling

- Use explicit error states.
- Prefer safe fallbacks.
- Do not swallow errors silently.

## Tests

- Update or add tests for changed behavior.
- Avoid brittle snapshot-only coverage when behavior-based assertions are possible.

## Documentation

- If implementation changed assumptions, update the relevant doc.
