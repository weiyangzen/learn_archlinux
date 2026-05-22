# Research: sources/base-system/acl/libacl/acl_copy_int.c

## Purpose
Imports legacy external binary ACL (`struct __acl`) into internal ACL object form.

## Important symbols/config
- `acl_copy_int(const void *buf_p)`.
- Validates size and entry-count divisibility.
- Creates internal entries by raw struct assignment (`entry_obj_p->eentry = *ent_p`), then canonical reorder.

## Dependencies
- Internal allocation/reorder/free helpers.
- `struct __acl` layout from `libacl.h`.

## Integration role
Inverse of `acl_copy_ext`; supports binary ACL interchange APIs.

## Risks
- Contains `/* XXX Convert to machine endianness */`, so cross-endian portability is unresolved.
- Malformed `x_size` leads to `EINVAL` fail-fast.

## Study notes
This path is distinct from xattr import; xattr path already enforces little-endian conversions.
