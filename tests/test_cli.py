from pathlib import Path

import pytest

from agentic.cli import main

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "agents.config.example.yml"


def test_validate_ok(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", "-c", str(EXAMPLE)]) == 0
    out = capsys.readouterr().out
    assert "ok: my-app" in out
    assert "gates: lint, types, tests" in out


def test_validate_missing_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["validate", "-c", str(tmp_path / "missing.yml")]) == 1
    assert "not found" in capsys.readouterr().err


def test_validate_invalid_config(tmp_path: Path) -> None:
    path = tmp_path / "agents.config.yml"
    path.write_text("project: {name: x, language: python}\ngates: []\n", encoding="utf-8")
    assert main(["validate", "-c", str(path)]) == 1
