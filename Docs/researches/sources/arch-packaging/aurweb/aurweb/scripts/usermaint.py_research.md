# Research: sources/arch-packaging/aurweb/aurweb/scripts/usermaint.py

## Purpose
Privacy/maintenance task that clears stale login IP address fields for inactive users.

## Important symbols/config
- `_main()`:
  - computes `limit_to = utcnow - 7 days`,
  - nulls `LastLoginIPAddress` where `LastLogin < limit_to`,
  - nulls `LastSSHLoginIPAddress` where `LastSSHLogin < limit_to`.
- `main()` initializes engine and executes updates inside transaction.

## Dependencies
- Internal: `aurweb.db`, `aurweb.time`, `User` model.
- External: SQLAlchemy `update` expression API.

## Integration role
- Scheduled hygiene job to reduce retention of stale IP metadata.

## Risks
- Conditions rely on timestamp fields being populated and comparable; null semantics depend on DB behavior.
- No row-count logging, so operational visibility is limited.

## Study notes
- Uses direct SQL `UPDATE` statements through session execution for efficient bulk updates.
