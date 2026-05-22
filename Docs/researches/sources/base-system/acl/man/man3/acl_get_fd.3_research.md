# Research: sources/base-system/acl/man/man3/acl_get_fd.3

## Purpose
Documents `acl_get_fd(3)`, retrieving access ACL via file descriptor.

## Important symbols/config
- Function: `acl_t acl_get_fd(int fd)`.
- Returns allocated ACL in working storage; free with `acl_free`.
- Access precondition: process needs permission to read object attributes.
- Key errors: `EBADF`, `ENOMEM`, `ENOTSUP`.

## Dependencies
- Header: `sys/acl.h`.
- Related persistence API: `acl_set_fd`.

## Integration role
Descriptor-oriented ACL read path for applications already operating on open FDs.

## Risks
- Unsupported FS/mount state causes `ENOTSUP`.
- Resource leaks if returned ACL is not released.

## Study notes
Prefer FD variant when avoiding TOCTOU risks associated with path lookups.
