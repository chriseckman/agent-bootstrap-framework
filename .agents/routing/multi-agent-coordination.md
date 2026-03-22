# Multi-Agent Coordination

Use subagents only when the task benefits from role separation.

Recommended split:
- `context-mapper`: read-only evidence gathering
- `template-drafter`: first-pass document drafting
- `doc-reviewer`: quality and conflict review

Do not let subagents silently approve their own outputs.
