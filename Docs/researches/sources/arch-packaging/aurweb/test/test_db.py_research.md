# Research: sources/arch-packaging/aurweb/test/test_db.py

## Purpose
Comprehensive DB utility tests: connection URL construction, backend selection, create/delete/commit helpers, executor paramstyle handling, dynamic test DB naming, and deadlock retry wrappers.

## Important Symbols / Config
- Stub classes: `Args`, `DBCursor`, `DBConnection` for controlled DB interaction simulation.
- Temp config helpers: `make_temp_config`, `make_temp_sqlite_config`, `make_temp_mysql_config`.
- Validates URL composition for sqlite/mysql with host/port/socket variants.
- Tests unsupported backend errors and `ConnectionExecutor` paramstyle mapping.
- Verifies CRUD helper flow (`db.create`, `db.delete`, `db.add_commit`).
- Tests decorators: `retry_deadlock` and `async_retry_deadlock` raising behavior.

## Dependencies
- `aurweb.config`, `aurweb.initdb`, `aurweb.db`.
- SQLAlchemy `OperationalError`.
- Built-in `sqlite3`, tempfile, mock.

## Integration Role
Foundational correctness layer for all DB-backed subsystems and tests.

## Risks
- Uses stubs/mocks for some backend branches; real-server behavior may still differ under latency/contention.

## Study Notes
- Includes explicit check for `aurweb.db.name()` fallback when `PYTEST_CURRENT_TEST` is absent.
