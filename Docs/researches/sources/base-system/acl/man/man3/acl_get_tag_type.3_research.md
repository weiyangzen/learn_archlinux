# Research: sources/base-system/acl/man/man3/acl_get_tag_type.3

## Purpose
Documents `acl_get_tag_type(3)`, retrieving the tag category of an ACL entry.

## Important symbols/config
- Function: `int acl_get_tag_type(acl_entry_t entry_d, acl_tag_t *tag_type_p)`.
- Error: `EINVAL` for invalid entry descriptor.
- Non-mutating; entry ordering remains unchanged.

## Dependencies
- Header: `sys/acl.h`.
- Works closely with qualifier and permission APIs.

## Integration role
Dispatch primitive that determines how to interpret entry qualifier/semantics.

## Risks
- Missing tag checks can lead to invalid qualifier operations.

## Study notes
Tag-first branching is a robust pattern for ACL entry parsers.
