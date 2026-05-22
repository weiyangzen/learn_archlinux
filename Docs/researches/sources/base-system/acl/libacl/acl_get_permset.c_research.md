# Research: sources/base-system/acl/libacl/acl_get_permset.c

## Purpose
Returns mutable permission-set handle for a given ACL entry.

## Important symbols/config
- `acl_get_permset(acl_entry_t entry_d, acl_permset_t *permset_p)`.
- Returns internal `entry_obj_p->eperm` externalized by `int2ext`.

## Dependencies
- Internal entry handle conversion.

## Integration role
Bridge between entry traversal and perm mutators (`acl_add_perm`, `acl_clear_perms`, etc.).

## Risks
- Returned permset handle aliases entry storage; lifetime tied to parent ACL.

## Study notes
Null `permset_p` is explicit `EINVAL` error path.
