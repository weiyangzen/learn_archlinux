# Research: sources/arch-packaging/aurweb/docker/health/smartgit.sh

## Purpose
Healthcheck for smartgit service by checking for active `uwsgi` process.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec pgrep uwsgi`

## Dependencies
- Runtime binary: `pgrep`
- Service runtime expected to expose `uwsgi` process name.

## Integration Role
- Wired in compose as `services.smartgit.healthcheck.test: "bash /docker/health/smartgit.sh"`.
- `nginx` depends on smartgit being healthy before startup.

## Risks
- Process liveness cannot detect app-level failures (e.g., bad routing/config under uWSGI).
- If process command line/name varies, health probe may produce false negatives.

## Study Notes
- Minimal implementation aligned with other process-presence health scripts.
- Prioritizes dependency gating speed over deep semantic validation.
