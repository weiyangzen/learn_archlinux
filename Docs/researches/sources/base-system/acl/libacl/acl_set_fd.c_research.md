# Research: sources/base-system/acl/libacl/acl_set_fd.c

## Purpose
Writes access ACL to an open file descriptor via xattr.

## Important symbols/config
- `acl_set_fd(int fd, acl_t acl)`.
- Converts ACL object with `__acl_to_xattr` then calls `fsetxattr(fd, ACL_EA_ACCESS, ...)`.
- Frees serialized buffer unconditionally after syscall.

## Dependencies
- Internal serializer and `fsetxattr`.

## Integration role
FD-oriented setter used directly and via permission-copy helpers.

## Risks
- No internal call to `acl_valid`; invalid ACL structures may be passed to kernel and fail late.

## Study notes
Function returns raw syscall result, preserving errno from kernel path.
