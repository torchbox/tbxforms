#!/usr/bin/env bash
# Build the Python package, then check the wheel holds exactly the files git
# tracks in tbxforms/. uv_build packages every file on disk, so an untracked
# file would otherwise end up on PyPI.
set -euo pipefail

uv build
# The wheel uv just built is the newest one in dist/
wheel="$(ls -t dist/tbxforms-*.whl | head -1)"
if ! diff <(unzip -Z1 "$wheel" | grep '^tbxforms/.*[^/]$' | sort) <(git ls-files tbxforms | sort); then
    echo "$wheel doesn't match git: < lines aren't tracked, > lines are missing from the wheel" >&2
    exit 1
fi
