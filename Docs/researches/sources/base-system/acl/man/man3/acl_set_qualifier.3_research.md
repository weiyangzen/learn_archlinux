# Research: sources/base-system/acl/man/man3/acl_set_qualifier.3

## Purpose
Documents `acl_set_qualifier(3)`, assigning user/group identifiers to ACL entries.

## Important symbols/config
- Function: `int acl_set_qualifier(acl_entry_t entry_d, const void *qualifier_p)`.
- Requires tag to be `ACL_USER` (expects `uid_t`) or `ACL_GROUP` (expects `gid_t`).
- Errors: invalid entry/tag/value (`EINVAL`), allocation failure (`ENOMEM`).

## Dependencies
- Header: `sys/acl.h`.
- Related APIs: `acl_set_tag_type`, `acl_get_qualifier`, `acl_create_entry`.

## Integration role
Binds named principal identity to ACL entries during ACL construction/editing.

## Risks
- Tag/qualifier type mismatch is a common programming error.
- Mentioned `acl_set_entry` in SEE ALSO appears stale/nonexistent in this subset.

## Study notes
Set tag first, then qualifier, then permissions for predictable entry initialization.
