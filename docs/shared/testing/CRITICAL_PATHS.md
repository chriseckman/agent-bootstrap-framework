
# Critical Paths

Use this file as a registry of project-level critical paths. Individual workspaces should reference the relevant subset in their `TEST_STRATEGY.md`.

## Example format

| Path | Why it is critical | Required coverage |
| --- | --- | --- |
| login and access | blocks all protected usage | E2E |
| create or submit primary record | core business flow | E2E |
| approve or publish workflow | operationally sensitive | E2E |
