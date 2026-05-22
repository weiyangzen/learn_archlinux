# Research: sources/arch-packaging/aurweb/test/test_term.py

## Purpose
Model validation tests for Terms records.

## Important symbols/config
- `test_term_creation` checks persisted fields and default `Revision == 1`.
- Null `Description` and null `URL` must raise `IntegrityError`.

## Dependencies
- `Term` model + DB transaction helpers.

## Integration role
Protects DB constraints and basic defaults for terms-of-service/legal text records.

## Risks and gaps
- No update/revision increment tests.
- Simple schema-level coverage only.

## Study notes
- Keep with migration changes affecting `terms` table defaults/constraints.
