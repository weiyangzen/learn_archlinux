# Research: sources/base-system/acl/libacl/acl_get_entry.c

## Purpose
Implements ACL entry iterator API over internal ring list.

## Important symbols/config
- `acl_get_entry(acl_t acl, int entry_id, acl_entry_t *entry_p)`.
- Supports `ACL_FIRST_ENTRY` reset and `ACL_NEXT_ENTRY` advancement via `acurr` cursor.
- Returns `1` when entry available, `0` at end, `-1` on errors.

## Dependencies
- Internal cursor/ring pointers and object validation.

## Integration role
Core traversal primitive used throughout high-level ACL manipulation and fallback code.

## Risks
- No strict validation of unsupported `entry_id` values.
- Cursor state is mutable and shared per ACL object; concurrent iteration patterns can conflict.

## Study notes
End-of-iteration is represented by container sentinel, not null pointer.
