"""Configuration for Agentic Engineering: the agents.config.yml file.

This is the only file a project edits to adopt the system. The schema is strict:
a typo fails loudly instead of silently changing how the agents behave.
"""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path

import yaml
from pydantic import BaseModel, ConfigDict, Field, ValidationError, field_validator

DEFAULT_CONFIG_FILE = "agents.config.yml"


class Role(StrEnum):
    """The four agent roles. These names are fixed: code, CLI and labels use them."""

    PLANNER = "planner"
    BUILDER = "builder"
    REVIEWER = "reviewer"
    GARDENER = "gardener"


class StrictModel(BaseModel):
    """Base for every config section: unknown keys are rejected."""

    model_config = ConfigDict(extra="forbid")


class Project(StrictModel):
    name: str = Field(min_length=1)
    language: str = Field(min_length=1)
    default_branch: str = "main"


class Gate(StrictModel):
    """A deterministic check. A non-zero exit code blocks the pull request."""

    name: str = Field(min_length=1)
    run: str = Field(min_length=1)
    required: bool = True


class AgentSettings(StrictModel):
    enabled: bool = True
    model: str = "claude-sonnet-5-5"
    max_issues_per_day: int = Field(default=3, ge=0)
    display_name: str | None = Field(default=None, min_length=1)


class Merge(StrictModel):
    auto_merge: bool = False
    require_label: str = "agent:auto-merge"


def _default_agents() -> dict[Role, AgentSettings]:
    return {role: AgentSettings() for role in Role}


class AgenticConfig(StrictModel):
    version: int = 1
    project: Project
    agents: dict[Role, AgentSettings] = Field(default_factory=_default_agents)
    gates: list[Gate] = Field(min_length=1)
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
        names = [gate.name for gate in gates]
        duplicates = sorted({name for name in names if names.count(name) > 1})
        if duplicates:
            raise ValueError(f"duplicate gate names: {', '.join(duplicates)}")
        return gates

    def display_name(self, role: Role) -> str:
        """Nickname of an agent, or its role name when it has none."""
        settings = self.agents.get(role)
        if settings is None or settings.display_name is None:
            return role.value
        return settings.display_name


class ConfigError(Exception):
    """The config file is missing, is not valid YAML, or breaks the schema."""


def load_config(path: str | Path = DEFAULT_CONFIG_FILE) -> AgenticConfig:
    """Read and validate a config file, raising ConfigError with a clear message."""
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
