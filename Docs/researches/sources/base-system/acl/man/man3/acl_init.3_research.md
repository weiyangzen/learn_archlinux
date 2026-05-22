# Research: sources/base-system/acl/man/man3/acl_init.3

## Purpose
Documents `acl_init(3)`, allocating empty ACL working storage with requested capacity hint.

## Important symbols/config
- Function: `acl_t acl_init(int count)`.
- Initializes ACL with zero entries, capacity at least `count`.
- Errors: `EINVAL` if count < 0, `ENOMEM` on allocation failure.

## Dependencies
- Header: `sys/acl.h`.
- Lifecycle end via `acl_free`.

## Integration role
Starting point for constructing ACLs from scratch in memory.

## Risks
- Count is not a validation substitute; created ACL remains invalid until required entries are added.

## Study notes
After initialization, build required base entries before attempting `acl_set_*` persistence.
