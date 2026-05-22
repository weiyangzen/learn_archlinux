# Research: sources/arch-packaging/aurweb/docker/health/mariadb.sh

## Purpose
Database readiness check using MariaDB admin ping, returning success only when server is responsive.

## Important Symbols / Config
- Shebang: `#!/bin/bash`
- Command: `exec mariadb-admin ping --silent`
- Silent mode relies purely on exit status for orchestration.

## Dependencies
- Runtime binary: `mariadb-admin`
- Reachable MariaDB server/socket configuration within container.

## Integration Role
- Used by both DB services:
  - `services.mariadb.healthcheck.test`
  - `services.mariadb_test.healthcheck.test`
- Readiness gate for `mariadb_init`, `git`, `cron`, and other dependent services.

## Risks
- Confirms server responsiveness but not schema/init completeness.
- If auth/socket defaults drift, ping may fail despite service process running.

## Study Notes
- Fits container-local DB checks where socket defaults are known.
- Shared probe script improves consistency across prod-like and test DB containers.
