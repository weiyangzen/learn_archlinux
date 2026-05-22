# Research: sources/base-system/acl/libacl/acl_extended_fd.c

## Purpose
Checks whether a file descriptor has extended ACL information beyond minimal ACL baseline.

## Important symbols/config
- `acl_extended_fd(int fd)`.
- Reads xattr sizes for `ACL_EA_ACCESS` and `ACL_EA_DEFAULT` using `fgetxattr`.
- Uses same `base_size` threshold logic as path-based helper.

## Dependencies
- `sys/xattr.h`, `acl_ea.h`, errno compatibility with `ENOATTR`/`ENODATA`.

## Integration role
FD-based counterpart to `acl_extended_file*` APIs for already-open files.

## Risks
- Distinguishes errors and “no ACL” by errno; callers must preserve errno if needed.

## Study notes
Size-only probing avoids pulling full ACL payload, making this a lightweight existence/complexity check.
