# Folder Research: sources/arch-packaging/archinstall/.github/workflows

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/.github/workflows/bandit.yaml`

- Status: `OK`
- Runs Bandit static security scanning for Python code on every push and pull request.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/flake8.yaml`

- Status: `OK`
- Runs Flake8 lint checks for Python style/quality on pushes and pull requests.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/github-pages.yml`

- Status: `OK`
- Builds Sphinx documentation and deploys it to GitHub Pages when docs change (or by manual dispatch).
- - Workflow name: `documentation`.

### `sources/arch-packaging/archinstall/.github/workflows/iso-build.yaml`

- Status: `OK`
- Builds an Arch Linux live ISO embedding current repository state and uploads the resulting ISO artifact.
- - Workflow name: `Build Arch ISO with ArchInstall Commit`.

### `sources/arch-packaging/archinstall/.github/workflows/mypy.yaml`

- Status: `OK`
- Executes static type checking with MyPy on pushes and pull requests.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/pylint.yaml`

- Status: `OK`
- Runs Pylint across the repository for code quality and convention checks.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/pytest.yaml`

- Status: `OK`
- Runs project automated tests via pytest for push and pull request validation.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/python-build.yml`

- Status: `OK`
- Builds the Python wheel on each push/PR, installs it, smoke-tests CLI scripts, and uploads distribution artifacts.
- - Workflow name: `Build archinstall`.

### `sources/arch-packaging/archinstall/.github/workflows/python-publish.yml`

- Status: `OK`
- Publishes archinstall to PyPI on release publication using trusted publishing (OIDC).
- - Workflow name: `Upload archinstall to PyPi`.

### `sources/arch-packaging/archinstall/.github/workflows/ruff-format.yaml`

- Status: `OK`
- Checks Python formatting compliance using Ruff formatter in diff mode.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/ruff-lint.yaml`

- Status: `OK`
- Runs Ruff lint checks for quick static code diagnostics on pushes and pull requests.
- - Trigger: `on: [push, pull_request]`.

### `sources/arch-packaging/archinstall/.github/workflows/translation-check.yaml`

- Status: `OK`
- Validates localization files and translation consistency when Python or locale assets change.
- - Workflow name: `Translation validation`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
