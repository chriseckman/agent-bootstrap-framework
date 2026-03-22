# Workflow: Bugfix

## Goal

Provide a lighter path for bugfixes while still maintaining document discipline.

## When to use

- a defect exists in an already-shipped feature
- the product scope is not changing materially
- the fix does not require new design exploration

## Required inputs

- bug report or reproduction steps
- affected feature docs
- acceptance doc for the affected feature
- local standards

## Recommended artifacts

- short bug note in `.agents/task-packs/backlog/`
- acceptance update if expected behavior was unclear
- lessons learned entry if the root cause was process-related

## Guardrail

Do not let the bugfix path become a loophole for unplanned feature work.
