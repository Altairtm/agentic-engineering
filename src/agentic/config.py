"""Project configuration: the single file a host project edits to adopt the system.

The config mirrors the trust pyramid:
  1. ``gates``        - deterministic checks (lint, types, tests). Agents cannot skip them.
  2. ``verification`` - runtime evidence (screenshots, reports) attached to every PR.
  3. ``prose``        - rules/skills/AGENTS.md. Last resort, never the first fix.
"""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

DEFAULT_CONFIG_FILE = "agents.config.yml"


class Role(StrEnum):
    PLANNER = "planner"
    BUILDER = "builder"
    REVIEWER = "reviewer"
    GARDENER = "gardener"


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Gate(_Strict):
    """A deterministic check. A non-zero exit code blocks the PR."""

    name: str = Field(min_length=1)
    run: str = Field(min_length=1)
    required: bool = True


class Verification(_Strict):
    """Runtime verification that produces evidence for the reviewer."""

    commands: list[Gate] = Field(default_factory=list)
    evidence_dir: str = ".agentic/evidence"
    feature_map: str | None = None


class Prose(_Strict):
    agents_md: str = "AGENTS.md"
    skills_dir: str | None = None


class AgentSettings(_Strict):
    enabled: bool = True
    model: str = "claude-sonnet-5-5"
    max_issues_per_day: int = Field(default=3, ge=0)


class Merge(_Strict):
    auto_merge: bool = False
    require_label: str = "agent:auto-merge"


class Project(_Strict):
    name: str = Field(min_length=1)
    language: str = Field(min_length=1)
    default_branch: str = "main"


class AgenticConfig(_Strict):
    version: int = 1
    project: Project
    agents: dict[Role, AgentSettings] = Field(
        default_factory=lambda: {role: AgentSettings() for role in Role}
    )
    gates: list[Gate] = Field(min_length=1)
    verification: Verification = Field(default_factory=Verification)
    prose: Prose = Field(default_factory=Prose)
    merge: Merge = Field(default_factory=Merge)

    @field_validator("version")
    @classmethod
    def _supported_version(cls, value: int) -> int:
        if value != 1:
            raise ValueError(f"unsupported config version {value}; expected 1")
        return value

    @field_validator("gates")
    @classmethod
    def _unique_gate_names(cls, gates: list[Gate]) -> list[Gate]:
        names = [g.name for g in gates]
        duplicates = sorted({n for n in names if names.count(n) > 1})
        if duplicates:
            raise ValueError(f"duplicate gate names: {', '.join(duplicates)}")
        return gates


class ConfigError(Exception):
    """Raised when the config file is missing or invalid."""


def load_config(path: str | Path = DEFAULT_CONFIG_FILE) -> AgenticConfig:
    config_path = Path(path)
    if not config_path.is_file():
        raise ConfigError(f"config file not found: {config_path}")
    try:
        raw = yaml.safe_load(config_path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise ConfigError(f"invalid YAML in {config_path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise ConfigError(f"{config_path} must contain a mapping at the top level")
    try:
        return AgenticConfig.model_validate(raw)
    except ValidationError as exc:
        raise ConfigError(f"invalid config in {config_path}:\n{exc}") from exc
