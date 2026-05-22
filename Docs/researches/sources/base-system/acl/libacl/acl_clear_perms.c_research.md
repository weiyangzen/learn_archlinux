# Research: sources/base-system/acl/libacl/acl_clear_perms.c

## Purpose
Implements POSIX `acl_clear_perms` by resetting an entry permset to no permissions.

## Important symbols/config
- `acl_clear_perms(acl_permset_t permset_d)`.
- Sets `sperm = ACL_PERM_NONE` after handle validation.

## Dependencies
- Internal permset handle conversion via `ext2int`.

## Integration role
Used during ACL construction when callers want explicit zeroed permissions before selective adds.

## Risks
- Invalid or stale permset handles return `-1` without additional context.

## Study notes
Acts as the inverse baseline for `acl_add_perm`.
