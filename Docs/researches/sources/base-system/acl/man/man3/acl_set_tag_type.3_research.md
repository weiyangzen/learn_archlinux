# Research: sources/base-system/acl/man/man3/acl_set_tag_type.3

## Purpose
Documents `acl_set_tag_type(3)`, updating ACL entry category tags.

## Important symbols/config
- Function: `int acl_set_tag_type(acl_entry_t entry_d, acl_tag_t tag_type)`.
- Errors: invalid entry descriptor or invalid tag value (`EINVAL`).

## Dependencies
- Header: `sys/acl.h`.
- Works with qualifier and permission setters to finalize entries.

## Integration role
Foundational type-selection step for ACL entry semantics.

## Risks
- Invalid tag setting can block subsequent qualifier operations.
- SEE ALSO includes `acl_set_entry` reference not present in this manifest.

## Study notes
Apply tag before any qualifier-dependent operation.
