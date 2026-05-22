# Research: sources/arch-packaging/aurweb/docker/test-mysql-entrypoint.sh

## Purpose
Adjusts aurweb DB config for test execution using privileged local root socket access and test notification tooling.

## Important Symbols / Config
- Sets:
  - `database.user='root'`
  - `database.host='localhost'`
  - `database.socket='/var/run/mysqld/mysqld.sock'`
- Unsets:
  - `database.password`
  - `database.port`
- Notification hook: `notifications.sendmail="$(pwd)/util/sendmail"`.

## Dependencies
- `aurweb-config` CLI and local MariaDB root socket auth.
- Repository path containing `util/sendmail` script.

## Integration Role
Ensures test harness can create/drop databases and intercept mail notifications in dockerized CI/dev workflows.

## Risks
- Root DB usage is intentionally high-privilege; unsuitable outside controlled test contexts.
- Relies on current working directory for sendmail path correctness.

## Study Notes
- This script is called by `tests-entrypoint.sh` before test command execution.
