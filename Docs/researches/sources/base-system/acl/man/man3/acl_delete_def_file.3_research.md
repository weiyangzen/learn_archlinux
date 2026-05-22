# Research: sources/base-system/acl/man/man3/acl_delete_def_file.3

## Purpose
Documents `acl_delete_def_file(3)`, removing a directory default ACL by path.

## Important symbols/config
- Function: `int acl_delete_def_file(const char *path_p)`.
- Applies only to directories; non-directory path gives `EINVAL`.
- No-op success if directory already lacks default ACL.
- Permission model: owner or `CAP_FOWNER`.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Related APIs: `acl_get_file`, `acl_set_file`.

## Integration role
Explicit cleanup path for default ACL configuration.

## Risks
- Filesystem capability and mount mode constraints (`ENOTSUP`, `EROFS`).
- Privilege errors (`EPERM`) common in automation contexts.

## Study notes
Linux `acl_set_file(..., ACL_TYPE_DEFAULT, empty_acl)` can also remove defaults; this page documents the dedicated API.
