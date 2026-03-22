
.PHONY: test list-workspaces refresh-index

test:
	python -m unittest discover -s .agents/agent_bootstrap/tests -p "test_*.py"

list-workspaces:
	python scripts/orchestrator.py list-workspaces

refresh-index:
	python scripts/orchestrator.py refresh-index
