# Research: sources/arch-packaging/aurweb/docker/health/cgit.sh

## Purpose
TCP liveness check for cgit-facing service by opening `/dev/tcp/127.0.0.1/${1}`; argument `${1}` is expected to be the cgit port.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec printf "" >>/dev/tcp/127.0.0.1/${1}`
- Positional parameter: `$1` (port), passed from compose (`3000` in this stack).

## Dependencies
- Bash `/dev/tcp` feature (non-POSIX extension).
- Local TCP listener on specified port.

## Integration Role
- Used by `services.cgit-fastapi.healthcheck.test`:
  - `"bash /docker/health/cgit.sh 3000"`
- Contributes to cgit-fastapi readiness before `nginx` starts routing.

## Risks
- Validates socket accept only; does not verify HTTP response correctness.
- Missing/invalid `$1` causes probe failure without descriptive output.

## Study Notes
- Probe avoids external tools (`nc`, `curl`), reducing image dependencies.
- Tight and fast check suitable for frequent `interval: 3s` health checks.
