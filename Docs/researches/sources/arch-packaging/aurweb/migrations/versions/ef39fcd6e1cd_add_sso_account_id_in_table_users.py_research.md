# Research: `ef39fcd6e1cd_add_sso_account_id_in_table_users.py`

## Purpose
Adds nullable `Users.SSOAccountID` column and unique constraint to support SSO identity linkage.

## Important Symbols / Config
- `revision = "ef39fcd6e1cd"`, `down_revision = "f47cad5d6d03"`
- `table_has_column(table, column_name)` uses SQLAlchemy `Inspector` to probe live schema.
- `upgrade()`:
  - Adds `sa.Column("SSOAccountID", sa.String(length=255), nullable=True)` if absent.
  - Creates unique constraint on `SSOAccountID`.
- `downgrade()`:
  - Drops unique constraint named `SSOAccountID` and then drops column if present.

## Dependencies
- Alembic operations.
- SQLAlchemy core + reflection inspector.

## Integration Role
Authentication/account integration migration introducing external identity mapping key.

## Risks
- Constraint naming may vary by backend when created with `None` name; downgrade assumes drop by name `SSOAccountID`.
- Uses deprecated `Inspector.from_engine` style in newer SQLAlchemy generations.

## Study Notes
- Idempotent column detection reduces failures in partially migrated environments.
