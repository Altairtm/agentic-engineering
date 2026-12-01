# Contributing

Thanks for your interest! Contributions from humans and agents are welcome.

## Setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

## Before opening a PR

```bash
ruff check . && ruff format --check .
mypy
pytest -q
```

## Workflow

1. Pick an issue from the **Agentic Engineering** project (or open one).
2. Create a branch: `feat/<issue-number>-short-name`.
3. Open a PR with `Closes #<issue-number>` and the evidence that it works.

## The golden rule

If a review comment repeats something said before, don't just fix it: propose a lint rule,
type or test that makes the mistake impossible (label `rule-proposal`).
