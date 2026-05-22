# Research: `9e3158957fd7_add_packagekeyword_packagebaseuid.py`

## Purpose
Adds a non-unique index on `PackageKeywords.PackageBaseID` (`KeywordsPackageBaseID`) to speed keyword lookups by package base.

## Important Symbols / Config
- `revision = "9e3158957fd7"`, `down_revision = "6441d3b65270"`
- `upgrade()`: `op.create_index("KeywordsPackageBaseID", "PackageKeywords", ["PackageBaseID"], unique=False)`
- `downgrade()`: drops the same index.

## Dependencies
- Alembic operations only.

## Integration Role
Query performance migration supporting joins/filtering on package keyword to base relationships.

## Risks
- No existence guard; rerun on partially-migrated DB could fail if index already exists.

## Study Notes
- Docstring says `PackageBaseUID`, while actual column is `PackageBaseID`.
