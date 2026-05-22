# Research: sources/base-system/acl/libacl/acl_set_file.c

## Purpose
Writes access/default ACL xattr to a path.

## Important symbols/config
- `acl_set_file(const char *path_p, acl_type_t type, acl_t acl)`.
- Maps type to `ACL_EA_ACCESS` or `ACL_EA_DEFAULT`; invalid type -> `EINVAL`.
- Serializes with `__acl_to_xattr` and calls `setxattr`.

## Dependencies
- Internal serializer, `setxattr`, ACL type constants.

## Integration role
Primary path-based ACL setter used by external callers and permission-copy routines.

## Risks
- Caller must ensure default ACL usage matches directory semantics; function itself does not enforce directory-only default ACL.

## Study notes
Behavior closely parallels `acl_set_fd` with extra type dispatch.
