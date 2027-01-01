"""Compat shims for the copier version we pin.

One shim today: copier's update flow builds its old/new copies in
`TemporaryDirectory` repos and cleans them up synchronously. On machines
running a git session-logging daemon (this one runs `git-ai`, which writes
`.git/ai/` logs and `refs/notes/ai` into every repo git touches —
asynchronously, after the git command returns), that cleanup races the
daemon's writes and fails with `[Errno 39] Directory not empty` on
`.git/objects`, aborting an otherwise successful update. Captured
2026-12-30: the surviving entries in a failed cleanup were `.git/ai/
working_logs/*` and a loose object under `.git/objects/83/`.

`ignore_cleanup_errors=True` makes copier tolerate the race: the temp repo
leaks into the system temp directory (harmless, cleaned by the OS's tmp
sweeper) instead of failing the update. Tests are deterministic without
daemon timing, and `ccc copy` on daemon-equipped machines stops flaking.
"""

from __future__ import annotations

import tempfile

import copier._main


class _TolerantTemporaryDirectory(tempfile.TemporaryDirectory):  # type: ignore[type-arg]
    """A TemporaryDirectory whose failed cleanup does not fail the caller."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        kwargs.setdefault("ignore_cleanup_errors", True)
        super().__init__(*args, **kwargs)  # type: ignore[arg-type]


def _install() -> None:
    """Swap copier's TemporaryDirectory for the tolerant variant, once."""
    if getattr(copier._main, "_ccc_cleanup_tolerance_installed", False):
        return
    copier._main.TemporaryDirectory = _TolerantTemporaryDirectory  # type: ignore[assignment]
    copier._main._ccc_cleanup_tolerance_installed = True  # type: ignore[attr-defined]


_install()
