# Research: sources/base-system/acl/libacl/acl_entries.c

## Purpose
Returns number of entries in an ACL object.

## Important symbols/config
- `acl_entries(acl_t acl)` returns `aused` or `-1` for invalid handle.

## Dependencies
- Internal ACL handle conversion.

## Integration role
Small utility used by validation/mask logic and fallback code (`__acl_apply_mask_to_mode`, permission copy).

## Risks
- Callers may misinterpret `-1` as entry count if errno is ignored.

## Study notes
Constant-time read of cached count, not traversal.
