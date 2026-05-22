# Research: sources/base-system/acl/libacl/acl_size.c

## Purpose
Reports serialized size needed for legacy `struct __acl` buffer representation.

## Important symbols/config
- `acl_size(acl_t acl)` returns `sizeof(struct __acl) + aused * sizeof(struct __acl_entry)`.

## Dependencies
- Internal ACL handle conversion.
- Legacy structure definitions in `libacl.h`.

## Integration role
Supports callers allocating buffers for `acl_copy_ext`.

## Risks
- Size pertains to library-internal external format, not Linux xattr format.

## Study notes
Constant-time computation from cached entry count.
