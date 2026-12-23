"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import vaultify


def test_version_is_set() -> None:
    assert vaultify.__version__
