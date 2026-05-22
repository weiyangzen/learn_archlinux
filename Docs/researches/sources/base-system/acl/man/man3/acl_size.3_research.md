# Research: sources/base-system/acl/man/man3/acl_size.3

## Purpose
Documents `acl_size(3)`, calculating required buffer length for external ACL serialization.

## Important symbols/config
- Function: `ssize_t acl_size(acl_t acl)`.
- Size corresponds to representation produced by `acl_copy_ext`.
- Non-mutating; entry order and descriptors remain stable.

## Dependencies
- Header: `sys/acl.h`.
- Consumer API: `acl_copy_ext`.

## Integration role
Safety/allocation helper for exporting ACLs without guesswork.

## Risks
- Invalid ACL pointer returns `-1` (`EINVAL`), so callers need defensive checks.

## Study notes
Always compute size immediately before export to avoid stale assumptions.
