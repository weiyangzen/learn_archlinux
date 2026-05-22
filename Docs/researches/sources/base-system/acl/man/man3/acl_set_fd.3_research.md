# Research: sources/base-system/acl/man/man3/acl_set_fd.3

## Purpose
Documents `acl_set_fd(3)`, applying an access ACL to an open file descriptor target.

## Important symbols/config
- Function: `int acl_set_fd(int fd, acl_t acl)`.
- Requires owner or `CAP_FOWNER` capability.
- Errors include `EBADF`, `EINVAL` (invalid ACL / too many entries), `ENOSPC`, `ENOTSUP`, `EPERM`, `EROFS`.

## Dependencies
- Header: `sys/acl.h`.
- Companion read API: `acl_get_fd`; validator: `acl_valid`.

## Integration role
Descriptor-based ACL persistence endpoint.

## Risks
- Failure modes span privilege, filesystem capability, capacity, and read-only state.

## Study notes
Validate ACL with `acl_valid` before applying to reduce avoidable syscall failures.
