# Research: sources/base-system/acl/libacl/acl_copy_entry.c

## Purpose
Copies one ACL entry’s content into another entry object.

## Important symbols/config
- `acl_copy_entry(acl_entry_t dest_d, acl_entry_t src_d)`.
- Copies tag, qualifier, permset fields, then reorders destination entry.

## Dependencies
- Internal entry conversion and `__acl_reorder_entry_obj_p`.

## Integration role
Used by parsing and mutation code to duplicate entry payloads while keeping ACL order invariant.

## Risks
- Reordering side effect may change traversal position expectations in external caller logic.

## Study notes
Copy is value-level; ownership of containers stays with original entry objects.
