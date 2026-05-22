# Research: sources/base-system/acl/libacl/acl_delete_entry.c

## Purpose
Removes an ACL entry from an ACL object and frees its storage.

## Important symbols/config
- `acl_delete_entry(acl_t acl, acl_entry_t entry_d)`.
- Updates iterator cursor `acurr` when deleting current entry.
- Unlinks ring node and decrements `aused`.

## Dependencies
- Internal ring structure and object free helper.

## Integration role
Supports mutable ACL editing flows and parser rollback-like operations.

## Risks
- No explicit check that entry belongs to given ACL container; cross-ACL misuse could corrupt lists.

## Study notes
Ring unlink is O(1); no full traversal needed.
