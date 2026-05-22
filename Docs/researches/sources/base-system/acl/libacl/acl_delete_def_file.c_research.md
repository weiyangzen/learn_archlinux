# Research: sources/base-system/acl/libacl/acl_delete_def_file.c

## Purpose
Deletes default ACL xattr from a path.

## Important symbols/config
- `acl_delete_def_file(const char *path_p)` calls `removexattr(path_p, ACL_EA_DEFAULT)`.
- Ignores `ENOATTR`/`ENODATA` (already absent) and treats that as success.

## Dependencies
- `sys/xattr.h`, `acl_ea.h` name constants.

## Integration role
Used by permission-copy code and callers that need to clear default ACL state on directories.

## Risks
- Behavior depends on filesystem support for xattrs/default ACLs.

## Study notes
Idempotent-by-design: “not found” is success.
