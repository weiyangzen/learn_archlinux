# Research: sources/base-system/acl/libacl/__acl_extended_file.c

## Purpose
Implements internal helper `__acl_extended_file` that checks whether a path has extended ACLs beyond minimal mode-equivalent ACL entries.

## Important symbols/config
- `__acl_extended_file(const char *path_p, ssize_t (*fun)(...))`.
- `base_size = sizeof(acl_ea_header) + 3 * sizeof(acl_ea_entry)` defines minimal ACL xattr size.
- Probes both `ACL_EA_ACCESS` and `ACL_EA_DEFAULT` xattrs.

## Dependencies
- `sys/xattr.h` getxattr-like callback.
- `byteorder.h`, `acl_ea.h` layout constants.
- Error handling via `ENOATTR`/`ENODATA`.

## Integration role
Used by public wrappers (`acl_extended_file`, `acl_extended_file_nofollow`) to centralize access/default ACL presence logic.

## Risks
- Assumes Linux ACL xattr binary layout and specific base size semantics.
- Any non-standard filesystem xattr behavior may produce false negatives/positives.

## Study notes
The callback injection pattern is intentionally used to share logic between follow and nofollow variants without duplicate code.
