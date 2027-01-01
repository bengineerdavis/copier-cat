"""The copier cleanup-race shim (_copier_compat).

The machine's git session-logging daemon writes `.git/ai/` entries into
every repo git touches, asynchronously after git returns. Copier's update
flow cleans its old/new copy repos synchronously and intermittently loses
that race: `os.rmdir('.git/objects')` fails `[Errno 39] Directory not
empty`, aborting an update that otherwise succeeded. The shim swaps
copier's TemporaryDirectory for one built with
`ignore_cleanup_errors=True`, so a lost race leaks a temp directory
instead of failing the run.

These tests simulate the race deterministically: `os.rmdir` is made to
fail once with ENOTEMPTY, exactly what the daemon's late write produces.
"""

from __future__ import annotations

import errno
import os
from pathlib import Path

import copier._main
import pytest

from copier_cat import _copier_compat


def test_shim_is_installed_over_copiers_temporary_directory() -> None:
    """Importing copier_cat swaps copier's TemporaryDirectory for the
    tolerant variant — before any update flow runs."""
    assert copier._main.TemporaryDirectory is _copier_compat._TolerantTemporaryDirectory


def test_tolerant_cleanup_survives_a_lost_daemon_race(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A late daemon write that lands after rmtree walked the tree leaves
    `.git/objects` non-empty; cleanup must not raise."""
    real_rmdir = os.rmdir
    refused = {"armed": True}

    def racing_rmdir(name, dir_fd=None):  # type: ignore[no-untyped-def]
        if refused["armed"] and name.endswith("objects"):
            refused["armed"] = False
            raise OSError(errno.ENOTEMPTY, "Directory not empty", name)
        return real_rmdir(name, dir_fd=dir_fd)

    monkeypatch.setattr(os, "rmdir", racing_rmdir)
    with copier._main.TemporaryDirectory() as arena:
        (Path(arena) / ".git" / "objects").mkdir(parents=True)
        (Path(arena) / ".git" / "objects" / "83" / "loose").mkdir(parents=True)
    # The context exited without raising: the failed rmdir was swallowed
    # (the directory leaked, which is the shim's accepted trade).


def test_plain_temporary_directory_still_raises_on_the_same_race() -> None:
    """The control: without the shim, the identical race raises — proving
    the shim (not stdlib behavior) is what tolerates it."""
    real_rmdir = os.rmdir
    refused = {"armed": True}

    def racing_rmdir(name, dir_fd=None):  # type: ignore[no-untyped-def]
        if refused["armed"] and name.endswith("objects"):
            refused["armed"] = False
            raise OSError(errno.ENOTEMPTY, "Directory not empty", name)
        return real_rmdir(name, dir_fd=dir_fd)

    import tempfile

    monkey = pytest.MonkeyPatch()
    monkey.setattr(os, "rmdir", racing_rmdir)
    try:
        with tempfile.TemporaryDirectory() as arena:
            (Path(arena) / ".git" / "objects").mkdir(parents=True)
        raise AssertionError("plain TemporaryDirectory tolerated the race")
    except OSError as error:
        assert error.errno == errno.ENOTEMPTY
    finally:
        monkey.undo()
