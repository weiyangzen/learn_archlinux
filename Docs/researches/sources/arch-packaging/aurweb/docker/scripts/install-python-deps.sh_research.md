# Research: `sources/arch-packaging/aurweb/docker/scripts/install-python-deps.sh`

## Purpose
Installs Python project dependencies using Poetry, with a Compose-specific mode that disables virtualenv creation and permits system package writes.

## Important symbols and config
- `set -eou pipefail`: strict shell behavior.
- `if [ ! -z "${COMPOSE+x}" ]; then ... fi`: feature flag for docker-compose context.
- `export PIP_BREAK_SYSTEM_PACKAGES=1`: allows pip/poetry operations against system Python in container.
- `poetry config virtualenvs.create false`: installs into current interpreter instead of isolated venv.
- `poetry install --no-interaction --no-ansi`: deterministic non-interactive install suitable for CI logs.

## Dependencies
- External commands: `poetry`.
- Poetry project metadata files (e.g., lock/config in repo root).
- Optional `COMPOSE` env var signaling runtime mode.

## Integration role
- Sits after OS dependency bootstrap (`install-deps.sh`) and before app/test execution scripts.
- Aligns containerized dependency installation behavior with compose development workflows.

## Risks
- System-site installation can pollute interpreter state when container layering is reused.
- Behavior depends on `COMPOSE`; missing/incorrect env var can cause unexpected venv usage.
- No explicit lock verification here; correctness depends on Poetry’s resolved state.

## Study notes
- Very small but high-impact script: it controls whether dependency isolation is enabled.
- Complements the earlier poetry install strategy in `install-deps.sh`.
