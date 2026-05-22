# Research: sources/base-system/acl/man/man3/acl_get_entry.3

## Purpose
Documents `acl_get_entry(3)` ACL entry iteration semantics.

## Important symbols/config
- Function: `int acl_get_entry(acl_t acl, int entry_id, acl_entry_t *entry_p)`.
- Iteration controls: `ACL_FIRST_ENTRY`, `ACL_NEXT_ENTRY`.
- Return values: `1` entry returned, `0` no more entries, `-1` error.
- Undefined behavior if `ACL_NEXT_ENTRY` used without proper initialization/reset context.

## Dependencies
- Header: `sys/acl.h`.
- Interaction-sensitive with mutating APIs (`acl_create_entry`, `acl_delete_entry`, `acl_calc_mask`, etc.).

## Integration role
Core traversal primitive for inspection, validation, and transformation operations.

## Risks
- Iterator state invalidation across ACL mutations is easy to mishandle.
- Error section uses `acl_p` naming despite `acl` arg (doc inconsistency only).

## Study notes
After any ACL mutation or reload, restart iteration with `ACL_FIRST_ENTRY`.
