# Research: sources/base-system/acl/man/man3/acl_cmp.3

## Purpose
Documents Linux-specific `acl_cmp(3)` equality comparison between ACL objects.

## Important symbols/config
- Function: `int acl_cmp(acl_t acl1, acl_t acl2)`.
- Return semantics: `0` equal, `1` different, `-1` error.
- Comparison dimensions: tag type, qualifier, permissions (entry-set equivalence both directions).

## Dependencies
- Header: `acl/libacl.h`.
- Library: `libacl`.

## Integration role
Useful for change detection before persisting ACL updates.

## Risks
- Non-portable extension.
- Return value `1` means “valid but different”, not failure.

## Study notes
Treat as set-equivalence check; do not assume preserved order significance.
