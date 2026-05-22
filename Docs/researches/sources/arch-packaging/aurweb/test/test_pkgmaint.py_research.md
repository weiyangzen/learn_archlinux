# Research: sources/arch-packaging/aurweb/test/test_pkgmaint.py

## Purpose
Validates `aurweb.scripts.pkgmaint` scheduled maintenance behavior on package records.

## Important symbols/config
- Fixtures: `user`, `packages` (creates 5 package/package-base records).
- Tests: `test_pkgmaint_noop`, `test_pkgmaint`.
- Script entrypoint under test: `pkgmaint.main()`.

## Dependencies
- `aurweb.db` transaction helper.
- `Package`, `PackageBase`, `User` models.
- `aurweb.time.utcnow()` for staleness setup.

## Integration role
Provides regression coverage for maintenance task execution safety (does not unexpectedly remove records) and intended expiry handling paths.

## Risks and gaps
- Existing assertions currently expect 5 packages after stale manipulation (commented-out stricter expectation indicates behavior changed or deferred).
- No explicit assertions on ancillary effects (notifications/logging).

## Study notes
- Treat this file as script-behavior contract snapshot; compare with script implementation before modifying cleanup semantics.
