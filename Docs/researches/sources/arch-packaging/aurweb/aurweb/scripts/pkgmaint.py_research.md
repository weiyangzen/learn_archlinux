# Research: sources/arch-packaging/aurweb/aurweb/scripts/pkgmaint.py

## Purpose
Former cleanup task for stale/reserved package bases; currently intentionally disabled.

## Important symbols/config
- `_main()` (inactive in current flow): deletes `PackageBase` rows older than one day where `PackagerUID` is `NULL`.
- `main()` returns immediately before DB setup/execution.

## Dependencies
- Internal: `aurweb.db`, `aurweb.time`, `PackageBase` model.
- External: SQLAlchemy `and_`.

## Integration role
- Historical maintenance script kept in tree for potential future reactivation.

## Risks
- If re-enabled without safeguards, may remove packages unintentionally (comment cites deleted user account edge case).
- Dead code path can drift from schema expectations over time.

## Study notes
- In-file comment explains deactivation rationale: removal of `setup-repo` flow and risk of unintended package removal.
