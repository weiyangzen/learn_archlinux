# Research: sources/base-system/acl/libacl/__acl_from_xattr.c

## Purpose
Parses raw Linux ACL xattr bytes into internal ACL objects and returns external `acl_t` handle.

## Important symbols/config
- `__acl_from_xattr(const char *ext_acl_p, size_t size)`.
- Validates `acl_ea_header` size, `ACL_EA_VERSION`, and entry-array alignment.
- Maps `ACL_USER`/`ACL_GROUP` IDs from little-endian; fixed tags use `ACL_UNDEFINED_ID`.
- Canonicalizes order via `__acl_reorder_obj_p`.

## Dependencies
- `acl_ea.h` serialized xattr structures.
- `byteorder.h` endian conversions.
- Internal allocators: `__acl_init_obj`, `__acl_create_entry_obj`, `__acl_free_acl_obj`.

## Integration role
Core decode path for `acl_get_fd`/`acl_get_file` and any xattr-origin ACL import.

## Risks
- Rejects unknown tags strictly (`EINVAL`), so forward-compatibility with future tag types is limited.
- Depends on correct endian macros and structure packing assumptions.

## Study notes
The function separates syntax validity (buffer layout/version) from semantic ordering by sorting entries after object creation.
