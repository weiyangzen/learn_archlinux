# Research: sources/arch-packaging/aurweb/docker/mariadb-init-entrypoint.sh

## Purpose
Normalizes aurweb database connection settings and optionally initializes schema via Python initdb module.

## Important Symbols / Config
- Writes config keys:
  - `database.name='aurweb'`
  - `database.user='aur'`
  - `database.password='aur'`
  - `database.host='localhost'`
  - `database.socket='/var/run/mysqld/mysqld.sock'`
  - unsets `database.port`.
- Init guard: if `NO_INITDB` is set, skips schema initialization.
- Schema init attempt: `python -m aurweb.initdb 2>/dev/null || /bin/true`.

## Dependencies
- `aurweb-config` CLI and Python module `aurweb.initdb` available in container.
- MariaDB socket path and credentials matching DB container setup.

## Integration Role
Shared bootstrap helper called by multiple service entrypoints to enforce consistent DB client config.

## Risks
- Swallows initdb errors (`|| /bin/true`), which can hide schema/setup failures.
- Hardcoded credentials tightly couple to local docker defaults.

## Study Notes
- `NO_INITDB` makes this script usable for config-only contexts (cron, git, fastapi).
