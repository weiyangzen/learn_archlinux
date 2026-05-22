# conflict.h Research

## Purpose
Declares internal conflict-analysis interfaces for dependency and file conflict checks.

## Important Symbols And Config
- `_alpm_conflict_dup`
- `_alpm_innerconflicts`
- `_alpm_outerconflicts`
- `_alpm_db_find_fileconflicts`
- Include guard: `ALPM_CONFLICT_H`

## Dependencies
- Includes `alpm.h`, `db.h`, `package.h`.

## Integration Role
- Shared API between transaction/dependency orchestration and conflict implementation.

## Risks
- Small header but high-impact APIs; signature changes propagate widely.
- Ownership of returned list elements is not documented in header and must be inferred from implementation.

## Study Notes
- Primarily internal `_alpm_*` interfaces; public free routines are exposed elsewhere.
