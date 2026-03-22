
# Contributing

When changing this scaffold:

- preserve the distinction between shared framework assets and live workspace assets
- keep root `AGENTS.md`, `.agents/skills/`, and `.codex/` first-class for Codex discovery
- keep bootstrap-only examples and templates under `.agents/agent_bootstrap/`
- update `FRAMEWORK_VERSION.md` and `CHANGELOG.md` when the structure or behavior changes materially
- prefer additive template changes over disruptive heading churn
- run the framework internal tests with `python -m unittest discover -s .agents/agent_bootstrap/tests -p "test_*.py"` before packaging changes
