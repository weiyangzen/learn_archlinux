# Research: sources/arch-packaging/aurweb/docker/health/ca.sh

## Purpose
Healthcheck probe for the `ca` service. It performs an HTTPS HEAD request against local CA endpoint `https://localhost:8443/` and exits with curl status.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec curl -qkiI 'https://localhost:8443/'`
- Uses TLS with `-k` (insecure cert acceptance), suitable for bootstrap/self-signed cert workflows.

## Dependencies
- Runtime binary: `curl`
- Network target: local listener on port `8443`

## Integration Role
- Wired in `sources/arch-packaging/aurweb/docker-compose.yml` as:
  - `services.ca.healthcheck.test: "bash /docker/health/ca.sh"`
- Determines readiness for downstream services (notably `nginx` depends on `ca` being healthy).

## Risks
- `-k` skips certificate validation; can mask trust-chain misconfiguration.
- Only probes HTTP reachability/handshake, not deeper CA functional readiness.

## Study Notes
- Very minimal by design: relies on process exit code.
- `exec` avoids extra shell process and propagates probe exit status directly.
