# Research: sources/arch-packaging/aurweb/docker/mariadb-entrypoint.sh

## Purpose
Initializes MariaDB data directory, boots temporary local server, provisions users/database grants for aurweb, and shuts down before handing off.

## Important Symbols / Config
- Data dir: `MYSQL_DATA=/var/lib/mysql`.
- Bootstrap command: `mariadb-install-db --user=mysql --basedir=/usr --datadir=$MYSQL_DATA`.
- Temporary daemon: `mariadbd-safe --skip-networking` with readiness loop via `mariadb-admin ping`.
- Provisioning SQL creates:
  - DB: `aurweb`
  - Users: `'aur'@'localhost'`, `'aur'@'%'`, `'root'@'%'`
  - Grants: full on `aurweb.*` to `aur`; global grant option for remote root.
- Shutdown: `mariadb-admin -uroot shutdown`.

## Dependencies
- MariaDB binaries and writable MySQL data directory.
- Root local socket auth available during bootstrap phase.

## Integration Role
Seeds the database service required by API, git auth, cron tasks, and tests in the Docker stack.

## Risks
- Static credentials (`aur`/`aur`) and broad grants are insecure beyond local/dev contexts.
- Duplicate `CREATE USER IF NOT EXISTS 'aur'@'%'` appears twice (harmless but redundant).
- Remote root access with grant option can be high risk if network exposure broadens.

## Study Notes
- Uses no-network bootstrap to perform setup before normal daemon startup command.
