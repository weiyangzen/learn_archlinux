# Research: sources/base-system/acl/man/man3/acl_delete_entry.3

## Purpose
Documents `acl_delete_entry(3)`, which removes one entry from an ACL object.

## Important symbols/config
- Function: `int acl_delete_entry(acl_t acl, acl_entry_t entry_d)`.
- Deletes targeted entry; descriptors to that entry become undefined.
- Other entry descriptors in same ACL remain valid.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Works with `acl_get_entry`, `acl_create_entry`, `acl_copy_entry`.

## Integration role
Structural edit primitive for ACL simplification or correction.

## Risks
- Error text appears to mention `acl_p` while function argument is `acl`; small documentation inconsistency.
- Descriptor lifetime pitfalls after deletion.

## Study notes
Re-iterate entries from `ACL_FIRST_ENTRY` after deletions; iteration state assumptions can become invalid.
