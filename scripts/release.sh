#!/usr/bin/env bash
# Usage: scripts/release.sh <major|minor|patch|version>
# Bumps both package versions, turns "## Unreleased" in CHANGELOG.md into the
# new version's heading, then commits, tags and pushes. CI does the rest.
set -euo pipefail

[ "$#" -eq 1 ] || { echo "Usage: $0 <major|minor|patch|version>" >&2; exit 1; }
[ "$(git branch --show-current)" = main ] || { echo "Run this on main" >&2; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo "Commit or stash your changes first" >&2; exit 1; }
git pull --ff-only
awk '/^## Unreleased/ {p = 1; next} /^## / {p = 0} p && /^- / {found = 1} END {exit !found}' CHANGELOG.md ||
    { echo "Nothing under ## Unreleased in CHANGELOG.md" >&2; exit 1; }

case "$1" in
    major | minor | patch) uv version --no-sync --bump "$1" ;;
    *) uv version --no-sync "$1" ;;
esac
version="$(uv version --short)"
npm version "$version" --no-git-tag-version
perl -pi -e "s|^## Unreleased\$|## Unreleased\n\n## [$version](https://github.com/torchbox/tbxforms/releases/tag/v$version)|" CHANGELOG.md

git commit -am "v$version"
git tag "v$version"
git push origin main "v$version"
