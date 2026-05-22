# Research: `c5a6a9b661a0_add_index_on_packagebases_popularity_.py`

## Purpose
Adds composite non-unique index `BasesPopularityName` on `PackageBases(Popularity, Name)`.

## Important Symbols / Config
- `revision = "c5a6a9b661a0"`, `down_revision = "e4e49ffce091"`
- `upgrade()`: `op.create_index("BasesPopularityName", "PackageBases", ["Popularity", "Name"], unique=False)`
- `downgrade()`: drops the index.

## Dependencies
- Alembic op API only.

## Integration Role
Performance optimization for sorted/filtered package base views where popularity and stable name ordering are combined.

## Risks
- Composite index helps specific query shapes; could increase write overhead on `PackageBases` updates.

## Study Notes
- Complements later RSS timestamp indexes and other PackageBases query optimizations.
