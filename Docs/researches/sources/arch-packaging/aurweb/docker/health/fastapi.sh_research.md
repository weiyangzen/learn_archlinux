# Research: sources/arch-packaging/aurweb/docker/health/fastapi.sh

## Purpose
Process-based healthcheck for FastAPI backend worker by searching for a process name supplied as `$1`.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec pgrep "$1"`
- Probe key: positional argument `$1`, sourced from `${FASTAPI_BACKEND}` in compose.

## Dependencies
- Runtime binary: `pgrep`
- Correct backend process naming convention.

## Integration Role
- Compose wiring:
  - `services.fastapi.command: /docker/scripts/run-fastapi.sh "${FASTAPI_BACKEND}"`
  - `services.fastapi.healthcheck.test: "bash /docker/health/fastapi.sh ${FASTAPI_BACKEND}"`
- Couples runtime backend selection with health detection.

## Risks
- Process existence != endpoint readiness; app can be running but unhealthy.
- Broad process-name matching may produce false positives in shared namespaces.

## Study Notes
- This probe is intentionally lightweight for fast startup gating.
- Accuracy depends heavily on uniqueness/stability of `${FASTAPI_BACKEND}` value.
