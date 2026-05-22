# Research: sources/arch-packaging/archinstall/.github/workflows/python-build.yml

## Purpose
Builds the Python wheel on each push/PR, installs it, smoke-tests CLI scripts, and uploads distribution artifacts.

## Important Symbols / Config
- Workflow name: `Build archinstall`.
- Trigger: `on: [push, pull_request]`.
- Job `deploy` in privileged Arch container.
- Setup:
  - Keyring and full system sync update.
  - Installs `python-uv`, `python-setuptools`, `python-pip`, and runtime deps (`python-pyparted`, `python-pydantic`, `python-textual`).
- Build/test flow:
  - `uv pip uninstall archinstall ... --system` to clear prior install.
  - `uv build --no-build-isolation --wheel`.
  - Install built wheel with `uv pip install dist/*.whl ... --no-build --no-deps`.
  - Smoke-run: `archinstall --script guided/only_hd/minimal -v`.
- Artifact upload:
  - Uploads `dist/*` as `archinstall` artifact.

## Dependencies
- `uv` toolchain and working package metadata.
- Wheel build compatibility with system-provided build deps.
- CLI script entrypoints for guided/only_hd/minimal modes.

## Integration Role
Combines packaging validation with executable smoke tests before merge.

## Risks
- `--no-deps` install assumes dependencies are already satisfied; missing deps may surface as runtime failures.
- Non-isolated build (`--no-build-isolation`) can hide missing pyproject build requirements.

## Study Notes
- This workflow gives higher confidence than build-only pipelines by testing installed wheel behavior.
