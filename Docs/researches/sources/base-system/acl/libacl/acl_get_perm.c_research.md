# Research: sources/base-system/acl/libacl/acl_get_perm.c

## Purpose
Tests whether specified permission bits are set in a permset.

## Important symbols/config
- `acl_get_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Validates standard bitmask and returns boolean integer.

## Dependencies
- Internal permset conversion via `ext2int`.

## Integration role
Read-side primitive used by mask application and caller-side ACL introspection.

## Risks
- Returns `-1` for invalid handles/masks; callers must not treat negative as true.

## Study notes
Supports checking combined masks as long as bits are subset of `rwx`.
