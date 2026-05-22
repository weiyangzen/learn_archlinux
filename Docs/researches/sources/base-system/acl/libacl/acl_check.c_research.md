# Research: sources/base-system/acl/libacl/acl_check.c

## Purpose
Performs semantic ACL validation and detailed error classification.

## Important symbols/config
- `acl_check(acl_t acl, int *last)` returns `0`, `-1`, or specific `ACL_*_ERROR` codes.
- State-machine enforces canonical tag sequence and uniqueness.
- Tracks whether mask is required (`needs_mask`) when named user/group entries exist.

## Dependencies
- Internal entry ring traversal and qualifier extraction macros.
- Error code constants mapped by `acl_error`.

## Integration role
Validation core used directly and via `acl_valid`; also useful for diagnostics with `last` index.

## Risks
- Assumes entries are already sorted/canonical; unsorted but semantically valid ACLs may fail as duplicates/missing.
- Distinguishes API misuse (`-1`) from ACL-invalid (`>0`), so callers must handle both correctly.

## Study notes
This function is the semantic gatekeeper; understanding its state progression is essential for debugging ACL parse/set failures.
