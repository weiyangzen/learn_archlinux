# Research: `be7adae47ac3_upgrade_voteinfo_integers.py`

## Purpose
Expands vote-count column types in `TU_VoteInfo` from `TINYINT(3, unsigned)` to `INTEGER(unsigned)` to prevent overflow as counts grow.

## Important Symbols / Config
- `revision = "be7adae47ac3"`, `down_revision = "56e2ce8e2ffa"`
- Type constants:
  - `UPGRADE_T = INTEGER(unsigned=True)`
  - `DOWNGRADE_T = TINYINT(3, unsigned=True)`
- `upgrade()` alters `Yes`, `No`, `Abstain`, `ActiveTUs`.
- `downgrade()` reverses those type changes.

## Dependencies
- Alembic op API.
- MySQL dialect types (`INTEGER`, `TINYINT`).

## Integration Role
Correctness/resilience migration ensuring governance vote tables can store realistic future counts.

## Risks
- Downgrade can truncate values if counts exceed TINYINT max (255 unsigned).
- Table name here is pre-rename (`TU_VoteInfo`), so sequence with later rename migration is critical.

## Study Notes
- Strong explanatory header documents rationale and production risk clearly.
