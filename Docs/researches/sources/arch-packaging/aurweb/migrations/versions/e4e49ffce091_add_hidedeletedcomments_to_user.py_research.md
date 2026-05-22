# Research: `e4e49ffce091_add_hidedeletedcomments_to_user.py`

## Purpose
Adds `HideDeletedComments` column to `Users` (via ORM `User` table metadata), with defensive handling if column already exists.

## Important Symbols / Config
- `revision = "e4e49ffce091"`, `down_revision = "9e3158957fd7"`
- `table = User.__table__`
- `upgrade()`:
  - `op.add_column(table.name, table.c.HideDeletedComments)` inside `try/except OperationalError`.
- `downgrade()` drops `HideDeletedComments`.

## Dependencies
- Alembic ops.
- SQLAlchemy `OperationalError`.
- ORM model `aurweb.models.user.User`.

## Integration Role
Introduces user preference/control field for comment visibility behavior.

## Risks
- Broad `OperationalError` catch may hide non-existence-related failures.
- No explicit default documented here; behavior depends on model/schema definition.

## Study Notes
- Error message explicitly logs skip condition, helping rerun observability.
