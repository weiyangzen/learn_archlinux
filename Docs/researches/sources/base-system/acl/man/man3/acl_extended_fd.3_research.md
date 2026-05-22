# Research: sources/base-system/acl/man/man3/acl_extended_fd.3

## Purpose
Documents Linux-specific `acl_extended_fd(3)`, checking whether a file descriptor has an extended access ACL.

## Important symbols/config
- Function: `int acl_extended_fd(int fd)`.
- Returns `1` if extended ACL exists, `0` if only minimal ACL semantics, `-1` on error.
- Extended ACL defined as entries beyond required trio (`ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`).

## Dependencies
- Header: `acl/libacl.h`.
- Related inspection APIs: `acl_get_fd`, `access(2)`.

## Integration role
Fast predicate for deciding whether deeper ACL read/format operations are needed.

## Risks
- `0` does not imply universal access; other mechanisms (e.g., MAC) may still restrict.
- `ENOTSUP` on unsupported filesystems must be handled explicitly.

## Study notes
Good pre-check in scanners that only report non-trivial ACLs.
