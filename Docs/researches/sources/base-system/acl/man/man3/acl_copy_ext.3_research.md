# Research: sources/base-system/acl/man/man3/acl_copy_ext.3

## Purpose
Documents `acl_copy_ext(3)`, exporting internal ACL representation into a contiguous external buffer.

## Important symbols/config
- Function: `ssize_t acl_copy_ext(void *buf_p, acl_t acl, ssize_t size)`.
- Output format is persistent/contiguous but intentionally unspecified.
- Buffer size should come from `acl_size(3)`.
- Errors: `EINVAL` (invalid ACL/size), `ERANGE` (buffer too small).

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Pair API: `acl_copy_int(3)` for import.

## Integration role
Serialization boundary for ACL transport/storage outside in-process working structures.

## Risks
- External format is opaque; callers must not parse it directly.
- Size mismatch handling required to avoid truncation failures.

## Study notes
Use `acl_size` then allocate exact buffer, then `acl_copy_ext`.
