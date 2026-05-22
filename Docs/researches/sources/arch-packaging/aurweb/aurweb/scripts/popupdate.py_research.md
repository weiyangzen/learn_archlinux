# Research: sources/arch-packaging/aurweb/aurweb/scripts/popupdate.py

## Purpose
Updates `PackageBase` vote counts and popularity scores, either globally (interval-based) or for specified package bases.

## Important symbols/config
- `run_variable(pkgbases=[])`:
  - builds `votes_subq` count and `pop_subq` weighted decay sum,
  - formula: `sum(pow(0.98, (now - VoteTS)/86400))` for non-null vote timestamps,
  - updates `NumVotes`, `Popularity`, and `PopularityUpdated`.
- Interval mode config:
  - `[git-archive] popularity-interval` to limit updates by age.
- `run_single(pkgbase)` integrates with FastAPI path by updating one row and refreshing ORM object.

## Dependencies
- Internal: `aurweb.config`, `aurweb.db`, `aurweb.time`, `PackageBase`, `PackageVote`.
- External: SQLAlchemy funcs (`func`, `coalesce`, `_sum`, `and_`), stdlib `datetime`.

## Integration role
- Shared popularity recomputation primitive for scheduled jobs and API-triggered single-package updates.

## Risks
- Mutable default arg `pkgbases=[]` is a Python anti-pattern (even if not mutated here).
- Popularity interval setting under `[git-archive]` is non-obvious coupling.
- Bulk `query.update(...)` may be heavy on large tables depending on DB backend/indexing.

## Study notes
- Uses DB scalar subqueries for in-place update instead of row-by-row Python loops.
