# Research: sources/base-system/acl/man/man3/acl_copy_entry.3

## Purpose
Documents `acl_copy_entry(3)`, copying one ACL entry into another existing entry descriptor.

## Important symbols/config
- Function: `int acl_copy_entry(acl_entry_t dest_d, acl_entry_t src_d)`.
- Supports cross-ACL copy.
- Fails if source/destination refer to the same entry.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Often used with `acl_create_entry` and `acl_get_entry`.

## Integration role
Entry-level cloning utility during ACL transformation or migration operations.

## Risks
- Destination must already exist; this API does not allocate entries.
- Descriptor misuse triggers `EINVAL`.

## Study notes
Typical sequence: create destination entry first, then copy, then adjust qualifier/tag/permset as needed.
