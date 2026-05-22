# Research: sources/base-system/acl/libacl/acl_add_perm.c

## Purpose
Implements POSIX API `acl_add_perm` to set permission bits in an ACL permset.

## Important symbols/config
- `acl_add_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Validates handle and allowed bits (`ACL_READ|ACL_WRITE|ACL_EXECUTE`).
- Updates via `sperm |= perm`.

## Dependencies
- Internal permset object conversion (`ext2int`).

## Integration role
Used by callers constructing/modifying ACL entries through standard POSIX interface.

## Risks
- Non-standard bits are rejected, which is correct for POSIX ACL but not extensible.

## Study notes
Simple bitwise mutator; error behavior depends entirely on handle validation and bitmask sanity.
