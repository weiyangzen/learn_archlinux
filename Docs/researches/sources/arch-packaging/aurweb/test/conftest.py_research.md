# Research: sources/arch-packaging/aurweb/test/conftest.py

## Purpose
Global pytest fixture layer for aurweb tests: database lifecycle, email cleanup, git helper fixture, and prometheus metric reset.

## Important Symbols / Config
- `test_engine()`: builds privileged SQLAlchemy engine (no database selected) from `aurweb.config`.
- `AlembicArgs`: stub argument object passed to `initdb.run`.
- `_create_database` / `_drop_database`: explicit DB create/drop helpers.
- `setup_email()`: clears suite-scoped mail artifacts from `Email.TEST_DIR`.
- Fixtures:
  - module scope: `setup_database`, `db_session`
  - function scope: `db_test`, `git`, `email_test`, `prometheus_test`
- Global test behavior tweak: `prometheus_client.values.ValueClass = MutexValue`.

## Dependencies
- `aurweb.config`, `aurweb.db`, `aurweb.initdb`, `aurweb.testing` utilities.
- SQLAlchemy engine/session stack.
- Prometheus client internals and filesystem mail test directory.

## Integration Role
Core substrate for almost all Python tests; enforces consistent DB migration/setup model and per-test table reset strategy.

## Risks
- Direct SQL `CREATE/DROP DATABASE` requires elevated DB privileges.
- Fixture misuse (forgetting `db_test`) can cause cross-test contamination.
- Global prometheus ValueClass mutation may affect tests that assume default behavior.

## Study Notes
- Design intentionally amortizes migration cost: migrate once per module, clear tables per function.
- The docstring provides canonical usage patterns for DB-dependent fixtures.
