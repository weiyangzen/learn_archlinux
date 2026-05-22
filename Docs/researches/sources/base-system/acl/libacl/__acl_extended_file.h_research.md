# Research: sources/base-system/acl/libacl/__acl_extended_file.h

## Purpose
Private header declaring the `__acl_extended_file` helper.

## Important symbols/config
- `int __acl_extended_file(const char *path_p, ssize_t (*)(...));`

## Dependencies
- Requires `ssize_t` and xattr-like callback signature in including unit.

## Integration role
Provides a shared prototype so both public wrappers can call the same internal implementation.

## Risks
- Signature drift between header and C implementation would break compilation.

## Study notes
This header is intentionally minimal and only exposes one private entry point.
