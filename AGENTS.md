# AGENTS.md

Rules for any AI agent working **on this repository**. Keep this file short: if a rule can be
a lint rule, a type or a test, it belongs there instead.

1. Every change must pass the gates: `ruff check .`, `ruff format --check .`, `mypy`, `pytest`.
2. One issue per PR. Reference it with `Closes #N`.
3. Fix root causes. No workarounds explained away in comments.
4. Comments are for *why*, never *what*. Prefer clear names over comments.
5. When you notice a recurring mistake, open an issue labeled `rule-proposal` describing the
   deterministic check that would prevent it.
6. Do not modify `.github/workflows/` or `pyproject.toml` tool settings without a human-approved issue.
