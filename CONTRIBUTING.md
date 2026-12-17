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

Publish your branch to test.pypi, as described in [Test a branch on test.pypi](#test-a-branch-on-testpypi).

## Publishing

Test builds and releases both run from the [Release workflow](https://github.com/torchbox/tbxforms/actions/workflows/release.yml), which runs the linters and tests before it publishes anything.

### Test a branch on test.pypi

1. Push your branch.
2. On the [Release workflow](https://github.com/torchbox/tbxforms/actions/workflows/release.yml) page, click **Run workflow**, pick your branch, then click **Run workflow** again.
3. When the run finishes, open it. Its summary shows the version it published (e.g. `4.4.0a57`) and the command to install it:

    ```bash
    # Using pip
    pip install --index-url https://test.pypi.org/simple/ --no-deps tbxforms==4.4.0a57

    # Using poetry
    poetry source add --priority=explicit testpypi https://test.pypi.org/simple/
    poetry add --source testpypi tbxforms==4.4.0a57
    ```

    If Poetry can't find the new version, clear its cache with `poetry cache clear --all .`.

4. Test it however you want :)
5. Once you're happy, move on to [Release a new version to production](#release-a-new-version-to-production) below.

### Release a new version to production

1. Check the "Unreleased" section of [CHANGELOG.md](CHANGELOG.md) covers everything in the release, including any upgrade considerations.
2. Run:

    ```bash
    git switch main && git pull
    nvm use
    ```

    Then run one of these, depending on the changes:
    - `scripts/release.sh major` for breaking changes
    - `scripts/release.sh minor` for new features
    - `scripts/release.sh patch` for fixes only

    The script bumps the versions, moves the "Unreleased" changelog entries under the new version, then commits, tags and pushes. The push says it bypassed branch protection, which is expected.

3. Open the new run on the [Release workflow](https://github.com/torchbox/tbxforms/actions/workflows/release.yml) page. Once the tests pass, click **Review deployments**, tick `release`, then click **Approve and deploy**.
4. When the run finishes, the new version is on [PyPI](https://pypi.org/project/tbxforms/), [npm](https://www.npmjs.com/package/tbxforms) and [GitHub](https://github.com/torchbox/tbxforms/releases).

If a publish step fails, fix the cause (usually the trusted publisher settings on PyPI or npm), then click **Re-run failed jobs** on the same run.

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
