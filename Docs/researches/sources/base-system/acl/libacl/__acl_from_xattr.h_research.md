# Research: sources/base-system/acl/libacl/__acl_from_xattr.h

## Purpose
Private declaration for xattr-to-ACL conversion helper.

## Important symbols/config
- `acl_t __acl_from_xattr(const char *ext_acl_p, size_t size);`

## Dependencies
- Internal `acl_t` and `size_t` definitions from surrounding includes.

## Integration role
Imported by getter APIs (`acl_get_fd`, `acl_get_file`) to decode xattr payloads.

## Risks
- No guards/comments; relies on include-order correctness.

## Study notes
This header keeps conversion internals out of public headers while still reusable across compilation units.
