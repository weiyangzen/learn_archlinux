# Research: sources/base-system/acl/man/man3/acl_delete_perm.3

## Purpose
Documents `acl_delete_perm(3)`, removing one permission bit from an ACL permission set.

## Important symbols/config
- Function: `int acl_delete_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Valid perm bits: `ACL_READ`, `ACL_WRITE`, `ACL_EXECUTE`.
- Idempotent behavior: deleting missing bit is not an error.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Companion APIs: `acl_add_perm`, `acl_get_perm`.

## Integration role
Fine-grained permission mutation in entry editing flows.

## Risks
- Same validity caveats as other permset APIs (`EINVAL` for bad descriptors/perm constants).

## Study notes
Use with `acl_clear_perms` when replacing, not tweaking, a permission profile.
