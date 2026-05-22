# Research: sources/base-system/acl/libacl/byteorder.h

## Purpose
Defines little-endian conversion macros for 16/32-bit ACL wire fields.

## Important symbols/config
- On big-endian builds: byte-swap implementations for `le16_to_cpu`/`le32_to_cpu` and inverse aliases.
- On little-endian builds: identity conversions.
- Controlled by `WORDS_BIGENDIAN`.

## Dependencies
- Integral typedefs `u_int16_t` / `u_int32_t` from system headers.

## Integration role
Used by xattr serializer/deserializer to maintain on-disk/wire format compatibility.

## Risks
- Uses legacy BSD-style integer typedef names; portability depends on platform headers.

## Study notes
Macros are intentionally low-overhead and branch-free at runtime.
