# Automation Permission Boundaries

## Agents may
- draft documents
- update draft docs
- generate or revise task packs
- implement within explicitly allowed files
- propose skips and decisions

## Agents may not finalize without approval
- Tier 3 changes
- document approvals
- skip approvals
- design-system changes
- security or auth changes without human review

## Orchestrator may
- update status files
- validate gates
- invoke Codex CLI in bounded steps
- record process logs
