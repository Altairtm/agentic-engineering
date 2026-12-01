"""Command line entry point: ``agentic``."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from agentic import __version__
from agentic.config import DEFAULT_CONFIG_FILE, ConfigError, load_config


def _cmd_validate(args: argparse.Namespace) -> int:
    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    enabled = [role.value for role, s in config.agents.items() if s.enabled]
    print(f"ok: {config.project.name} ({config.project.language})")
    print(f"  gates: {', '.join(g.name for g in config.gates)}")
    print(f"  agents: {', '.join(enabled) or 'none'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="agentic", description="Reusable multi-agent system for software projects."
    )
    parser.add_argument("--version", action="version", version=f"agentic {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="validate agents.config.yml")
    validate.add_argument("-c", "--config", default=DEFAULT_CONFIG_FILE)
    validate.set_defaults(func=_cmd_validate)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    result: int = args.func(args)
    return result


if __name__ == "__main__":
    raise SystemExit(main())
