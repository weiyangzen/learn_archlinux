# Research: sources/base-system/acl/libacl/acl_copy_ext.c

## Purpose
Exports internal ACL object to legacy external `struct __acl` memory representation.

## Important symbols/config
- `acl_copy_ext(void *buf_p, acl_t acl, ssize_t size)`.
- Computes required bytes: header + `aused * struct __acl_entry`.
- Returns `ERANGE` when caller buffer is too small.

## Dependencies
- Internal `struct __acl` / `struct __acl_entry` definitions in `libacl.h`.

## Integration role
Compatibility path for APIs that move ACL data through caller-managed binary buffers.

## Risks
- Function returns `0` on success instead of size, which differs from some caller expectations/documentation patterns.
- Commented-out endian conversion indicates representation assumptions about host/kernel compatibility.

## Study notes
The direct `*ent_p++ = entry_obj_p->eentry` copy implies internal and external entry structs are intentionally aligned.
