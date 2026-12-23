"""Public CLI behavior."""

import json
from importlib.metadata import version

import pytest

from pyvmancer.cli import main


def test_version(capsys):
    """The CLI and installed distribution advertise the same release."""
    with pytest.raises(SystemExit) as result:
        main(["--version"])
    assert result.value.code == 0
    assert capsys.readouterr().out.strip() == f"pyvmancer {version('pyvmancer')}"


def test_programs_active(monkeypatch, capsys, shell, byte_transport):
    """The active folder is listed without selecting an author."""
    monkeypatch.setattr("pyvmancer.cli.open_shell", lambda **kwargs: shell)
    byte_transport.on("programs list", '{"programs":["Isotherm","Quilt"]}')
    assert main(["programs", "--active"]) == 0
    assert json.loads(capsys.readouterr().out) == ["Isotherm", "Quilt"]


def test_programs_conflicting_scope():
    """An explicit author cannot be combined with the active folder."""
    with pytest.raises(SystemExit) as result:
        main(["programs", "--active", "--author", "lzx"])
    assert result.value.code == 2
