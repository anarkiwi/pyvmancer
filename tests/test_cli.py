"""Public CLI metadata."""

from importlib.metadata import version

import pytest

from pyvmancer.cli import main


def test_version(capsys):
    """The CLI and installed distribution advertise the same release."""
    with pytest.raises(SystemExit) as result:
        main(["--version"])
    assert result.value.code == 0
    assert capsys.readouterr().out.strip() == f"pyvmancer {version('pyvmancer')}"
