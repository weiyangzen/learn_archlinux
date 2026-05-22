# Research: sources/base-system/acl/libacl/acl_cmp.c

## Purpose
Compares two ACLs for semantic equality under canonical ordering.

## Important symbols/config
- `acl_cmp(acl_t acl1, acl_t acl2)` returns `0` equal, `1` different, `-1` on invalid handles.
- Compares entry count, tag type, permission set, and qualifier IDs for `ACL_USER`/`ACL_GROUP`.

## Dependencies
- Internal ACL object conversion and ring traversal.

## Integration role
Supports callers needing idempotence checks before writes or policy diffs.

## Risks
- Assumes canonical order; equal sets in different order compare as different unless reordered earlier.
- Returns tri-state (`-1/0/1`), so boolean-only handling is unsafe.

## Study notes
Comparison is structural on normalized representation, not textual representation.
