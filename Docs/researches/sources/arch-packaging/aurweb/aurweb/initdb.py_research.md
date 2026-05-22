# Research: `sources/arch-packaging/aurweb/aurweb/initdb.py`

## Purpose
CLI utility to initialize aurweb database schema and seed required reference data; optionally sync Alembic migration state.

## Important Symbols / Config
- `feed_initial_data(conn)`: inserts bootstrap rows for `AccountTypes`, `DependencyTypes`, `RelationTypes`, `RequestTypes`.
- `run(args)`:
- `aurweb.config.rehash()` reloads config.
- Optional Alembic config sanity check/stamping (`head`).
- `aurweb.schema.metadata.create_all(engine)` creates schema.
- CLI flags:
- `-v/--verbose`
- `--no-alembic` toggles migration stamping.

## Dependencies
- `argparse`, `alembic.command`, `alembic.config`.
- Internal: `aurweb.db`, `aurweb.schema`, `aurweb.aur_logging`.

## Integration Role
Operational bootstrap entrypoint for new instances and test environments.

## Risks
- Running against non-empty DB can cause seed collisions/side effects depending on current state.
- `create_all` plus manual seed inserts must stay aligned with migrations and constraints.

## Study Notes
Pair with migration docs to understand when to use this initializer versus migration-only workflows.
