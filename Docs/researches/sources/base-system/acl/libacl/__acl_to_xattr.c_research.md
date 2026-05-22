# Research: sources/base-system/acl/libacl/__acl_to_xattr.c

## Purpose
Serializes an internal ACL object into Linux xattr binary format.

## Important symbols/config
- `__acl_to_xattr(const acl_obj *acl_obj_p, size_t *size)`.
- Writes `acl_ea_header.a_version = ACL_EA_VERSION`.
- Emits each `acl_ea_entry` tag/perm in little-endian; sets `e_id` only for user/group tags.

## Dependencies
- `acl_ea.h` structure definitions.
- `byteorder.h` endian conversion macros.
- Internal ring iteration macro.

## Integration role
Used by `acl_set_fd` and `acl_set_file` before `fsetxattr`/`setxattr` syscalls.

## Risks
- Allocates single contiguous buffer; caller must free.
- Assumes callers validated ACL semantics before serialization.

## Study notes
`ACL_UNDEFINED_ID` is written for non-qualified tags, matching kernel ACL xattr conventions.
