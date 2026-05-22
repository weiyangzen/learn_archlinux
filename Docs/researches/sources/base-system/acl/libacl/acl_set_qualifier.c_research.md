# Research: sources/base-system/acl/libacl/acl_set_qualifier.c

## Purpose
Sets qualifier ID on user/group ACL entries.

## Important symbols/config
- `acl_set_qualifier(acl_entry_t entry_d, const void *tag_qualifier_p)`.
- Accepts only `ACL_USER` and `ACL_GROUP`; others -> `EINVAL`.
- Calls `__acl_reorder_entry_obj_p` after update.

## Dependencies
- Internal entry conversion and reorder helper.

## Integration role
Required for constructing named-user/group entries through POSIX API.

## Risks
- No null-check on `tag_qualifier_p`; invalid pointer causes undefined behavior.

## Study notes
Reordering after qualifier change keeps sorted invariant by numeric ID.
