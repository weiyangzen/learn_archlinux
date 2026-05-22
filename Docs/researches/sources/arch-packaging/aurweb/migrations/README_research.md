# Research: sources/arch-packaging/aurweb/migrations/README

## Purpose
This README defines operational guidance for managing `aurweb` database schema changes using Alembic. It sets the expected migration workflow, common commands, and troubleshooting steps for environment/config errors.

## Important Symbols / Config / Commands
- Primary tool: `alembic` (with SQLAlchemy-backed migrations).
- Upgrade command: `alembic upgrade head` (run from aurweb project root).
- Migration creation flow:
  1. Edit `aurweb/schema.py`.
  2. Generate migration: `alembic revision --autogenerate -m "..."`.
  3. Review generated migration.
  4. Apply with `alembic upgrade head`.
  5. Commit migration file.
- Rollback guidance: `alembic downgrade -1` and then remove migration file if needed.
- Environment hints:
  - Use `PYTHONPATH=.` when `aurweb` module is not importable.
  - Run from project root where `alembic.ini` exists.
  - Set `AUR_CONFIG` to resolve missing `[database]` section issues.

## Dependencies
- Alembic runtime and config (`alembic.ini`).
- SQLAlchemy migration autogeneration model metadata.
- aurweb Python package import path (`aurweb` module).
- Project config source tied to `AUR_CONFIG`.

## Integration Role
This file is procedural glue between developers and migration tooling. It aligns schema edits in `aurweb/schema.py` with generated migration scripts in this migrations environment and ensures commands are executed with the expected runtime context.

## Risks
- Manual DB schema edits bypassing Alembic can desynchronize metadata and migration history.
- Running Alembic outside project root can fail config resolution.
- SQLite limitations can make downgrades/reworks fragile, increasing chance of local dev inconsistencies.
- Missing `PYTHONPATH`/`AUR_CONFIG` may lead to false-negative failures unrelated to migration logic.

## Study Notes
- Treat this file as the canonical contributor playbook for migration authoring.
- The troubleshooting section indicates common onboarding friction points and implicit environment prerequisites.
- The guidance implies migration quality control relies on human review of autogeneration output.
