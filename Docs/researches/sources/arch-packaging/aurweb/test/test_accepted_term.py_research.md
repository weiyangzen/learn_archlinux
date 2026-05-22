# Research: sources/arch-packaging/aurweb/test/test_accepted_term.py

## Purpose
Unit tests for `AcceptedTerm` model creation and relationship integrity (`User` <-> `Term`).

## Important Symbols / Config
- Fixtures: `user`, `term`, `accepted_term` with `db.begin()` lifecycle.
- Uses `USER_ID` default account type for user setup.
- Validates relationship links via `accepted_terms` backrefs.
- Negative tests expect `IntegrityError` for null `User` or null `Term`.

## Dependencies
- `aurweb.db` transaction helpers.
- Models: `AcceptedTerm`, `Term`, `User`.
- Autouse `db_test` fixture from `conftest.py`.

## Integration Role
Protects terms-of-service acceptance data integrity used by account and policy flows.

## Risks
- Focuses on ORM-level constraints; does not cover route-level acceptance workflows.

## Study Notes
- Minimal and focused; good base for adding timestamp/duplicate acceptance edge cases later.
