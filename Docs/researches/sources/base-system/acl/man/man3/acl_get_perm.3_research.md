# Research: sources/base-system/acl/man/man3/acl_get_perm.3

## Purpose
Documents Linux-specific `acl_get_perm(3)`, querying one permission bit in a permission set.

## Important symbols/config
- Function: `int acl_get_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Returns `1` present, `0` absent, `-1` error.
- Valid `perm`: `ACL_READ`, `ACL_WRITE`, `ACL_EXECUTE`.

## Dependencies
- Header: `acl/libacl.h`.
- Mutator companions: `acl_add_perm`, `acl_delete_perm`, `acl_clear_perms`.

## Integration role
Read-side predicate used after constructing or loading ACL entries.

## Risks
- Misinterpreting `0` (permission absent) as API failure.

## Study notes
Use to confirm effective construction before serializing/applying ACL changes.
