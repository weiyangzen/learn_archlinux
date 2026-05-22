# Research: sources/base-system/acl/man/man3/acl_create_entry.3

## Purpose
Documents `acl_create_entry(3)`, which appends a new entry to an ACL object.

## Important symbols/config
- Function: `int acl_create_entry(acl_t *acl_p, acl_entry_t *entry_p)`.
- New entry defaults: `ACL_UNDEFINED_TAG`, `ACL_UNDEFINED_ID`, empty permissions.
- May reallocate ACL storage and update `*acl_p`.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Follow-up setters: `acl_set_tag_type`, `acl_set_qualifier`, `acl_set_permset`.

## Integration role
Primary construction API for custom ACL assembly.

## Risks
- Reallocation semantics mean stale ACL pointers are hazardous if caller ignores updated `*acl_p`.
- Newly created entry is invalid until fully populated.

## Study notes
Immediately set tag/qualifier/permset after creation to avoid partially-defined ACL states.
