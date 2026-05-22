# Research: sources/arch-packaging/devtools/src/lib/db/move.sh

## Purpose
Implements `pkgctl_db_move`, a thin CLI wrapper that moves one or more package bases from one binary repository to another by invoking remote dbscripts over SSH.

## Important Symbols and Config
- `DEVTOOLS_INCLUDE_DB_MOVE_SH`: include guard to prevent double sourcing.
- `_DEVTOOLS_LIBRARY_DIR`: library root (defaults to `@pkgdatadir@`).
- `pkgctl_db_move_usage()`: help text and examples.
- `pkgctl_db_move()`: parses `--help`, enforces minimum positional args, then executes remote `db-move`.
- `PACKAGING_REPO_RELEASE_HOST`: required environment/config endpoint for SSH target.

## Dependencies
- Sources `lib/common.sh` for shared helpers (notably `die`).
- Requires `ssh` client and remote `db-move` command availability on the release host.
- Uses Bash arrays and positional argument handling.

## Integration Role
Called as part of devtools `pkgctl db` workflows to promote/reposition packages across repos (for example staging to testing or testing to stable). It delegates all repository mutation to server-side dbscripts.

## Risks and Edge Cases
- No local validation of source/target repo names; invalid repos fail remotely.
- Relies on remote host reachability and operator SSH auth.
- `set -e` causes immediate exit on any non-zero command; suitable for safety, but brittle in partially degraded environments.

## Study Notes
- Very small wrapper by design: local responsibility is argument hygiene and dispatch.
- Main behavioral contract is argument count (`SOURCE_REPO TARGET_REPO PKGBASE...`) and no extra flags beyond help.
