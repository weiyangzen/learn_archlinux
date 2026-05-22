# Research: sources/base-system/acl/man/man3/acl_get_permset.3

## Purpose
Documents `acl_get_permset(3)`, obtaining a permission-set descriptor from an ACL entry.

## Important symbols/config
- Function: `int acl_get_permset(acl_entry_t entry_d, acl_permset_t *permset_p)`.
- Returned descriptor references entry-owned permission set directly.
- Error: `EINVAL` for invalid entry descriptor.

## Dependencies
- Header: `sys/acl.h`.
- Used with permission operations and entry metadata getters/setters.

## Integration role
Bridge between entry-level and permission-bit-level ACL APIs.

## Risks
- Descriptor is tied to entry lifetime; stale usage after entry invalidation is unsafe.

## Study notes
Obtain permset fresh when iterating mutable ACLs to avoid using invalidated descriptors.
