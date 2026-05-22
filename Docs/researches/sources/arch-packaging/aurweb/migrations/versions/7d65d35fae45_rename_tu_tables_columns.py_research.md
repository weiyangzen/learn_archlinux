# Research: `7d65d35fae45_rename_tu_tables_columns.py`

## Purpose
Renames TU-related tables and one column to generalized names:
- `TU_VoteInfo` -> `VoteInfo`
- `TU_Votes` -> `Votes`
- `ActiveTUs` -> `ActiveUsers`

## Important Symbols / Config
- `revision = "7d65d35fae45"`, `down_revision = "6a64dd126029"`
- Uses:
  - `op.rename_table(...)`
  - `op.alter_column(... new_column_name=...)`
- Declares `existing_type=INTEGER(unsigned=True)` for safe column rename metadata.

## Dependencies
- Alembic op API.
- MySQL dialect type import `sqlalchemy.dialects.mysql.INTEGER`.

## Integration Role
Terminology normalization at schema level, following prior account-type label changes.

## Risks
- Renames can break raw SQL, reporting, or external integrations that still reference old table names.
- Requires clean migration ordering because subsequent revisions reference new names.

## Study Notes
- Downgrade is symmetric and explicit, supporting rollback where needed.
