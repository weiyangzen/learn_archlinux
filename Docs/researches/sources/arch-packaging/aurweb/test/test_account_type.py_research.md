# Research: sources/arch-packaging/aurweb/test/test_account_type.py

## Purpose
Validates `AccountType` model behavior, string representation, persistence, and relationship binding with `User`.

## Important Symbols / Config
- Fixture `account_type` creates temporary `AccountType("TestUser")` and tears it down.
- `test_account_type` checks `ID`, `__str__`, `__repr__`, and query equivalence.
- `test_user_account_type_relationship` verifies `User.AccountType` mapping.

## Dependencies
- `aurweb.db` CRUD/query helpers.
- Models: `AccountType`, `User`.

## Integration Role
Guards identity/authorization foundational data model semantics.

## Risks
- Single synthetic account type; no coverage of built-in constant IDs or permission policy mapping.

## Study Notes
- Explicit user cleanup prevents FK conflicts during fixture teardown.
