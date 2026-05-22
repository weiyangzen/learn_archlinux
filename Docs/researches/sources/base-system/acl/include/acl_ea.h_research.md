# Research: sources/base-system/acl/include/acl_ea.h

## Purpose
Defines Linux extended-attribute (xattr) wire representation for POSIX ACLs and helper size/count utilities.

## Important symbols/config
- Xattr keys:
- `ACL_EA_ACCESS = "system.posix_acl_access"`
- `ACL_EA_DEFAULT = "system.posix_acl_default"`
- Format version: `ACL_EA_VERSION = 0x0002`.
- Binary structs:
- `acl_ea_entry` with `e_tag`, `e_perm`, `e_id`.
- `acl_ea_header` with `a_version` and flexible entry array (`a_entries[0]`).
- Inline helpers:
- `acl_ea_size(int count)`: total bytes for header + entries.
- `acl_ea_count(size_t size)`: validates blob size and returns entry count, `-1` on malformed size.

## Dependencies
- Assumes integer typedefs (`u_int16_t`, `u_int32_t`) from surrounding include chain.
- Consumed by code translating between in-memory ACL objects and filesystem xattr payloads.

## Integration role
Acts as the serialization boundary between libacl userspace logic and kernel/filesystem ACL storage format.

## Risks
- `a_entries[0]` is legacy flexible-array idiom; compiler warnings or strict C modes may require compatibility handling.
- Endianness/packing assumptions are implicit; cross-platform interpretation must match kernel ABI expectations.
- `acl_ea_count` only validates length arithmetic, not semantic correctness of entries.

## Study notes
- Clear separation between schema constants and safety helpers makes this a critical low-level format header.
- Version field indicates possible future migration path for ACL xattr format evolution.
