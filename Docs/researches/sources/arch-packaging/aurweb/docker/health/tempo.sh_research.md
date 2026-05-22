# Research: sources/arch-packaging/aurweb/docker/health/tempo.sh

## Purpose
HTTP liveness probe for Grafana Tempo service by requesting `http://tempo:3200/status`.

## Important Symbols / Config
- Shebang: `#!/bin/sh`
- Command: `exec wget -q http://tempo:3200/status -O /dev/null`
- POSIX shell style for compatibility with third-party container environment.

## Dependencies
- Runtime binary: `wget`
- Docker-network DNS resolution for `tempo` host.

## Integration Role
- Wired as `services.tempo.healthcheck.test: "sh /docker/health/tempo.sh"`.
- `fastapi` and `grafana` services declare dependency on healthy Tempo.
- Script is bind-mounted into Tempo container from repository path.

## Risks
- Endpoint-level liveness only; does not validate ingestion/query pipeline correctness.
- Compose TODO indicates endpoint suitability may need future confirmation.

## Study Notes
- Mirrors Prometheus probe structure for operational consistency.
- Suitable as a low-cost readiness signal for distributed tracing stack startup.
