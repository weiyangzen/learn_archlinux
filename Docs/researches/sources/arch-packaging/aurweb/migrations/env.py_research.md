# Research: sources/arch-packaging/aurweb/migrations/env.py

## Purpose
`env.py` is Alembic’s execution environment entrypoint for aurweb. It configures logging, binds Alembic autogeneration metadata to `aurweb.schema.metadata`, and dispatches migration execution in offline or online mode.

## Important Symbols / Config
- `config = context.config`: Alembic config handle.
- `target_metadata = aurweb.schema.metadata`: schema metadata used for autogenerate diffs.
- Logger setup gate:
  - `config.attributes.get("configure_logger", True)` controls `logging.config.fileConfig(...)`.
- Core functions:
  - `run_migrations_offline()` configures URL-only context with `literal_binds=True` and named paramstyle.
  - `run_migrations_online()` creates SQLAlchemy engine and connection, then configures Alembic context with live connection.
- DB helpers from `aurweb.db`:
  - `name()` for logging DB target.
  - `get_sqlalchemy_url()` for engine/context URL.
- Dispatcher:
  - `if context.is_offline_mode(): ... else: ...`

## Dependencies
- `alembic.context` for migration orchestration.
- `sqlalchemy` and `sqlalchemy.pool.NullPool` for online engine setup.
- Internal modules:
  - `aurweb.db` (connection URL + DB name abstraction).
  - `aurweb.schema` (SQLAlchemy metadata source).
- Logging config file referenced by Alembic config.

## Integration Role
This file bridges aurweb-specific database configuration and metadata into Alembic’s generic migration framework. It is the runtime pivot that makes migration scripts executable in both SQL-emission and direct-connection workflows.

## Risks
- If `aurweb.schema.metadata` diverges from real schema intent, autogeneration output can be incorrect.
- Misconfigured logging file or Alembic config attributes can affect observability during migration runs.
- `NullPool` avoids pooled reuse but may impact performance for repeated migration tasks (usually acceptable for migration jobs).
- Incorrect `aurweb.db.get_sqlalchemy_url()` behavior will break both offline and online migration modes.

## Study Notes
- Offline mode is useful for SQL script generation and environments without DBAPI connectivity.
- Online mode is authoritative for applying migrations to a live database.
- The design keeps environment-specific DB details centralized in `aurweb.db`, reducing Alembic-layer coupling.
