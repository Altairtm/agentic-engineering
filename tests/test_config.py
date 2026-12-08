from pathlib import Path

import pytest

from agentic.config import ConfigError, Role, load_config

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "agents.config.example.yml"


def write(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "agents.config.yml"
    path.write_text(text, encoding="utf-8")
    return path


def test_example_config_is_valid() -> None:
    config = load_config(EXAMPLE)
    assert config.project.name == "my-app"
    assert [gate.name for gate in config.gates] == ["lint", "types", "tests"]
    assert config.agents[Role.BUILDER].max_issues_per_day == 3


def test_minimal_config_fills_defaults(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        "project: {name: x, language: python}\ngates:\n  - {name: tests, run: pytest}\n",
    )
    config = load_config(path)
    assert set(config.agents) == set(Role)
    assert config.merge.auto_merge is False


def test_missing_file_raises(tmp_path: Path) -> None:
    with pytest.raises(ConfigError, match="not found"):
        load_config(tmp_path / "missing.yml")


def test_invalid_yaml_raises(tmp_path: Path) -> None:
    path = write(tmp_path, "project: [unclosed\n")
    with pytest.raises(ConfigError, match="invalid YAML"):
        load_config(path)


def test_gates_are_required(tmp_path: Path) -> None:
    path = write(tmp_path, "project: {name: x, language: python}\ngates: []\n")
    with pytest.raises(ConfigError):
        load_config(path)


def test_duplicate_gate_names_rejected(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        "project: {name: x, language: python}\n"
        "gates:\n  - {name: t, run: a}\n  - {name: t, run: b}\n",
    )
    with pytest.raises(ConfigError, match="duplicate gate names"):
        load_config(path)


def test_unknown_keys_rejected(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        "project: {name: x, language: python}\ngates: [{name: t, run: a}]\nsurprise: 1\n",
    )
    with pytest.raises(ConfigError):
        load_config(path)


def test_display_name_defaults_to_role(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        "project: {name: x, language: python}\n"
        "gates: [{name: t, run: a}]\n"
        "agents:\n  planner: {display_name: Chungfluns}\n",
    )
    config = load_config(path)
    assert config.display_name(Role.PLANNER) == "Chungfluns"
    assert config.display_name(Role.BUILDER) == "builder"


def test_empty_display_name_rejected(tmp_path: Path) -> None:
    path = write(
        tmp_path,
        "project: {name: x, language: python}\n"
        "gates: [{name: t, run: a}]\n"
        "agents:\n  planner: {display_name: ''}\n",
    )
    with pytest.raises(ConfigError):
        load_config(path)
