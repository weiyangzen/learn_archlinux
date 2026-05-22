# Research: sources/base-system/acl/libacl/acl_get_file.c

## Purpose
Reads access or default ACL for a filesystem path, with mode/default fallbacks.

## Important symbols/config
- `acl_get_file(const char *path_p, acl_type_t type)`.
- Selects xattr key by `ACL_TYPE_ACCESS` vs `ACL_TYPE_DEFAULT`.
- Retries with exact buffer size on `ERANGE`.
- Fallbacks:
  - Access ACL missing -> `acl_from_mode(stat.st_mode)`.
  - Default ACL missing on directory -> `acl_init(0)`.
  - Default ACL missing on non-directory -> `EACCES`.

## Dependencies
- `getxattr`, `stat`, internal `__acl_from_xattr`.

## Integration role
Primary path-based ACL read API used by permission-copy and external callers.

## Risks
- `EACCES` choice for default ACL on non-directory may surprise callers expecting `EINVAL`.
- Stack allocation strategy same caveat as FD variant.

## Study notes
Differentiates ACL types early; invalid type immediately sets `EINVAL`.
