# Research: sources/base-system/acl/man/man3/acl_from_mode.3

## Purpose
Documents Linux-specific `acl_from_mode(3)`, creating minimal ACL from `mode_t` permission bits.

## Important symbols/config
- Function: `acl_t acl_from_mode(mode_t mode)`.
- Produces ACL with only `ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER` entries.
- Error: `ENOMEM` on allocation failure.

## Dependencies
- Header: `acl/libacl.h`.
- Complementary check API: `acl_equiv_mode(3)`.

## Integration role
Conversion helper when moving from traditional file mode workflows into ACL APIs.

## Risks
- Result intentionally lacks named-user/group granularity and default ACL semantics.

## Study notes
Useful bootstrap ACL for incremental extension via `acl_create_entry`.
