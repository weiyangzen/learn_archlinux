# Research: `f2701a76f4a9_add_primary_key_to_sessions_usersid.py`

## Purpose
Enforces one session per user by converting `Sessions.UsersID` from non-unique key to `PRIMARY KEY`, while preserving foreign key integrity and cleaning duplicates.

## Important Symbols / Config
- `revision = "f2701a76f4a9"`, `down_revision = "38e5b9982eea"`
- `_FK_QUERY`: queries `INFORMATION_SCHEMA.KEY_COLUMN_USAGE` for FK constraint name on `Sessions.UsersID`.
- `_get_fk_name(conn)`: resolves FK name dynamically.
- `upgrade()`:
  - Deletes duplicate session rows per `UsersID`, keeping highest `SessionID`.
  - If FK exists: single `ALTER TABLE` drops FK, drops key, adds PK, re-adds FK with `ON DELETE CASCADE`.
  - If no FK: drops key then adds PK directly.
- `downgrade()` performs symmetric PK -> key rollback with FK preservation logic.

## Dependencies
- Alembic op API.
- SQLAlchemy `text` for raw SQL query object.
- MySQL/MariaDB `INFORMATION_SCHEMA` layout and DDL semantics.

## Integration Role
Critical integrity migration addressing concurrent-login race condition at DB constraint level.

## Risks
- MySQL-specific SQL; portability to sqlite/postgres is not provided.
- Data-loss-by-design for duplicates (keeps latest `SessionID` only).
- Assumes `SessionID` is valid recency proxy.

## Study Notes
- Strong operational comments explain why FK/index swap must be atomic.
- This migration sits at the tip of the provided chain and materially changes session model behavior.
