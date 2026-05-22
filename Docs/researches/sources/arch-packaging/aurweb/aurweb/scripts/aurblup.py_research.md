# Research: sources/arch-packaging/aurweb/aurweb/scripts/aurblup.py

## Purpose
Synchronizes official package/provider data from configured ALPM sync DBs into `OfficialProvider` table and builds blacklist/provider mapping.

## Important symbols/config
- `_main(force=False)`: pulls repo metadata via `pyalpm`, computes:
  - `blacklist`: package names and replaced names.
  - `providers`: tuples `(pkgname, provided_name)`.
  - `repomap`: tuple -> repository name.
- Config keys:
  - `[aurblup] db-path`
  - `[aurblup] sync-dbs` (space-separated)
  - `[aurblup] server` (supports `%s` substitution per repo)
- DB reconciliation logic:
  - delete stale providers,
  - insert new providers,
  - update repo name moves.

## Dependencies
- External: `pyalpm`, SQLAlchemy `and_`.
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.util`, `OfficialProvider`.

## Integration role
- Periodic metadata ingestion job feeding package search/provider behavior against official repos.

## Risks
- Network/repo update failures are not handled in granular try/except blocks.
- `blacklist` is built but not persisted/returned in this script, so downstream use must be elsewhere.
- Reconciliation uses set comparisons on potentially large datasets; runtime grows with repo size.

## Study notes
- `main()` initializes DB engine then executes `_main(force)`.
