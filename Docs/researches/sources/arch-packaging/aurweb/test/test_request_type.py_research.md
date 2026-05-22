# Research: sources/arch-packaging/aurweb/test/test_request_type.py

## Purpose
Validates package request type model behavior and display-name mapping.

## Important symbols/config
- Tests creation, null-name normalization (`Name == ""`), and `name_display()` for `DELETION_ID`, `ORPHAN_ID`, `MERGE_ID`.

## Dependencies
- `RequestType` model and DB access.

## Integration role
Locks down request-type metadata used across request workflows and UI labels.

## Risks and gaps
- No negative tests for unknown IDs in `name_display`.
- Assumes static meaning of seed constants.

## Study notes
- Pair with `test_requests.py` and `test_pkgbase_routes.py` for end-to-end request behavior.
