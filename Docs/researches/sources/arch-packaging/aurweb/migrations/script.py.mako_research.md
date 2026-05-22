# Research: sources/arch-packaging/aurweb/migrations/script.py.mako

## Purpose
This Mako template defines the skeleton for newly generated Alembic migration revision files. It standardizes revision metadata fields and `upgrade`/`downgrade` function structure.

## Important Symbols / Template Fields
- Header placeholders:
  - `${message}`, `${up_revision}`, `${down_revision}`, `${create_date}`.
- Imports scaffold:
  - Always imports `op` and `sqlalchemy as sa`.
  - Optional `${imports}` insertion for generated/custom imports.
- Alembic identifiers:
  - `revision`, `down_revision`, `branch_labels`, `depends_on`.
- Migration bodies:
  - `upgrade()` injects `${upgrades}` or `pass`.
  - `downgrade()` injects `${downgrades}` or `pass`.

## Dependencies
- Alembic revision generation engine.
- Mako templating evaluation used by Alembic.
- Expected runtime symbols in generated revisions: `alembic.op` and `sqlalchemy` namespace.

## Integration Role
This template controls consistency of migration files produced by `alembic revision`, ensuring aurweb migration scripts follow a predictable format compatible with `env.py` execution and Alembic version tracking.

## Risks
- Template-level changes affect all future migrations and can introduce systemic issues if metadata fields or imports are malformed.
- Defaulting to `pass` can allow empty upgrade/downgrade stubs to slip in if reviewers miss incomplete migrations.
- Over-customization can reduce compatibility with upstream Alembic expectations.

## Study Notes
- This is a generation-time artifact, not runtime migration logic by itself.
- Reviewers should verify generated `upgrades`/`downgrades` content rather than trusting the scaffold.
- The minimal default format keeps migration diffs easy to compare across revisions.
