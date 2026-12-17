# Contribution Guidelines

Thank you for considering to help this project.

We welcome all support, whether on bug reports, code, design, reviews, tests, documentation, and more.

## Development

### Installation

With Python 3.11+, Node 24, and [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, run:

```bash
git clone git@github.com:torchbox/tbxforms.git
cd tbxforms/
uv sync
pre-commit install
npm install
```

### Testing

This project uses [pytest 7.0.x](https://docs.pytest.org/en/7.0.x/) and [tox](https://github.com/tox-dev/tox) for backend testing.

Generally you should use `tox`, though for quick testing during development you may want to just run `pytest` for ease.

#### Run tests using single package versions

`uv run pytest` will run tests in whatever Python/package versions you have activated/installed.

#### Run tests against all supported package versions

`uv run tox` will run tests against our supported package matrix.

#### Updating snapshots

If your changes cause the snapshot tests to fail:

1. Verify that the changes you have caused are expected - don't just blindly update the snapshots, they're there for a reason.
2. Run `uv run pytest --snapshot-update` to update the snapshots.

#### Testing `tbxforms` in a real-world project

`tbxforms` can also be published to https://test.pypi.org/project/tbxforms/ to
make it easier to test changes to the package within a real-world project.

##### Publishing to test.pypi

To publish a new version of `tbxforms` to test.pypi:

1. Push your branch
2. Run the [Release workflow](https://github.com/torchbox/tbxforms/actions/workflows/release.yml) on your branch: click "Run workflow" and pick the branch (or run `gh workflow run release.yml --ref <branch>`). Once the tests pass, it publishes the branch to test.pypi as an alpha of the next minor version, numbered by the run (e.g. `4.4.0a57`). The run's summary page shows the install command

##### Installing the alpha/test version

Install the exact alpha version. test.pypi also has stable versions of `tbxforms`, which pip and Poetry would pick instead:

```bash
# Using poetry
poetry source add --priority=explicit testpypi https://test.pypi.org/simple/
poetry add --source testpypi tbxforms==4.4.0a57

# Using pip
pip install --index-url https://test.pypi.org/simple/ --no-deps tbxforms==4.4.0a57
```

(note, you may need to clear your project's poetry cache if Poetry cannot find the latest version: `poetry cache clear --all .`)

## Publishing

The [Release workflow](https://github.com/torchbox/tbxforms/actions/workflows/release.yml) runs the linters and tests from `test.yml` before it publishes anything. You can still run `pre-commit run --all-files` and `uv run tox` locally first, as described in [Development](#development).

1. Check the "Unreleased" section of CHANGELOG.md covers everything in the release, including any upgrade considerations
2. On an up-to-date `main`, run `scripts/release.sh minor` (or `major`, `patch`, or a version such as `4.4.0`). It bumps the version in `pyproject.toml` and `package.json` and their lockfiles, turns "Unreleased" into the new version's heading, then commits, tags and pushes
3. Approve the `release` deployment in the tag's Release workflow run. Once the tests pass, it publishes the packages to pypi.org and npmjs.com, then creates the [GitHub release](https://github.com/torchbox/tbxforms/releases) from the version's changelog section

## Common tasks

### Updating govuk-frontend

Everything within the `/static/sass/govuk/` directory is mostly unmodified,
except that:

1. all instances of "govuk-" have been replaced with "tbxforms-"
2. unused .scss files and all other file types (.js, .md, .njk) have been deleted
3. imports to unused .scss files have been commented-out (not removed, to make tracing changes easier)
4. added `calc()` to equations to avoid Dart Sass 2.0.0 deprecation warning

There's also some overrides in `/static/sass/govuk-overrides/` to be aware of.

This list also acts as a checklist for updating [govuk-frontend](https://github.com/alphagov/govuk-frontend) in the future.
