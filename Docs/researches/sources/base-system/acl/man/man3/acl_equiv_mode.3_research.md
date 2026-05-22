# Research: sources/base-system/acl/man/man3/acl_equiv_mode.3

## Purpose
Documents Linux-specific `acl_equiv_mode(3)` for determining whether ACL can be represented by classic `mode_t` bits.

## Important symbols/config
- Function: `int acl_equiv_mode(acl_t acl, mode_t *mode_p)`.
- Equivalent ACL constraints: only `ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`, and rwx perms.
- Returns `0` if equivalent, `1` otherwise, `-1` on error.

## Dependencies
- Header: `acl/libacl.h`.
- Companion creator: `acl_from_mode(3)`.

## Integration role
Bridge between ACL and traditional Unix permission models.

## Risks
- Return code `1` is a valid non-equivalent state, not failure.

## Study notes
Use for down-conversion checks when targeting tools/filesystems with limited ACL semantics.
