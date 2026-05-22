# Research: sources/arch-packaging/aurweb/docker/health/sshd.sh

## Purpose
Healthcheck for git-over-SSH service using process liveness (`sshd`) instead of active connection checks.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Inline rationale comment: avoids connection-based probes that spam git service logs.
- Command: `exec pgrep sshd`

## Dependencies
- Runtime binary: `pgrep`
- Expected process name `sshd`.

## Integration Role
- Used in compose as `services.git.healthcheck.test: "bash /docker/health/sshd.sh"`.
- `cgit-fastapi` and `fastapi` depend transitively on healthy git/sshd service.

## Risks
- Process-level check misses authentication/subsystem failures that only appear on real SSH sessions.
- Name-based detection can be brittle across alternative SSH daemon packaging.

## Study Notes
- Comment documents an operational tradeoff: lower observability depth for cleaner logs.
- This script intentionally differs from endpoint probes to reduce side effects.
