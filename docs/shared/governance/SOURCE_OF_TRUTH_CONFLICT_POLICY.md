# Source-of-Truth Conflict Policy

When approved documents disagree:

1. stop the active phase
2. log the conflict in the workspace status file
3. create a decision record if the resolution is durable
4. update or supersede the losing document
5. resume only after the conflict is explicit and traceable

Never silently pick one approved document over another.
