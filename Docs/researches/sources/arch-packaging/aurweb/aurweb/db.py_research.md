# Research: `sources/arch-packaging/aurweb/aurweb/db.py`

## Purpose
Database abstraction layer combining SQLAlchemy engine/session management with helper CRUD utilities and legacy raw-connection compatibility wrappers.

## Important Symbols / Config
- Driver map: `DRIVERS = {"mysql": "mysql+mysqldb"}`.
- DB naming:
- `test_name()` derives suite-scoped DB name from `PYTEST_CURRENT_TEST`.
- `name()` hashes `test/*` names to safe deterministic DB names.
- Global memos:
- `_sessions` and `_engines` keyed by DB name.
- Session/ORM helpers: `get_session`, `query`, `create`, `add`, `delete`, `delete_all`, `begin`, `rollback`, `refresh`.
- Deadlock retries:
- `retry_deadlock` and `async_retry_deadlock` retry up to 10 times for MySQL "Deadlock found" `OperationalError`.
- Engine setup:
- `get_sqlalchemy_url()` builds URL from `[database]` config, mysql/socket/port logic, limited sqlite path.
- `get_engine()` creates/instruments engine (optional OpenTelemetry SQLAlchemy instrumentation).
- Cleanup: `kill_engine`, `pop_session`, `pop_engine`.
- Legacy raw API:
- `ConnectionExecutor` adjusts paramstyle across mysql/sqlite.
- `Connection` opens MySQLdb/sqlite connection and exposes `execute/commit/close`.

## Dependencies
- SQLAlchemy, optional OpenTelemetry SQLAlchemy instrumentation.
- MySQLdb for raw MySQL connection path.
- Internal config and util helpers.

## Integration Role
Primary DB backbone for ORM queries across app modules (`asgi`, `rpc`, `statistics`, `ratelimit`, etc.). Also supports tests and legacy scripts with raw SQL execution behavior.

## Risks
- Global engine/session state in-process can leak across tests if not torn down.
- Deadlock retries recurse; bounded but still stacks nested calls.
- Mixed legacy raw connection and SQLAlchemy paths increase maintenance complexity.
- SQLite path remains partially retained mainly for tests/sharness and may drift from production behavior.

## Study Notes
Validate transaction boundaries in caller code because session is configured `autocommit=True`; explicit `begin()` usage is critical for atomic updates.
