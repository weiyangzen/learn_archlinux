# Research: sources/arch-packaging/aurweb/test/test_exceptions.py

## Purpose
Verifies stringification/message contracts for aurweb custom exception classes.

## Important Symbols / Config
- Covers broad exception set: `AurwebException`, `MaintenanceException`, `BannedException`, `AlreadyVotedException`, `BrokenUpdateHookException`, `Invalid*`, `NotVotedException`, `PackageBaseExistsException`, `PermissionDeniedException`, `InvalidRepositoryNameException`, `InvariantError`.
- Each test raises and asserts exact `str(exc)` output.

## Dependencies
- Module under test: `aurweb.exceptions`.

## Integration Role
Locks error message format used by routes/scripts and potentially by tests/log parsing.

## Risks
- Exact-string assertions are brittle against wording/localization refactors.

## Study Notes
- Provides fast regression alerts for user-facing/diagnostic error contract drift.
