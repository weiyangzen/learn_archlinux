# Research: sources/base-system/acl/libacl/acl_valid.c

## Purpose
POSIX validation wrapper that maps `acl_check` result to `0/-1` + errno style.

## Important symbols/config
- `acl_valid(acl_t acl)`.
- Calls `acl_check(acl, NULL)`; if positive semantic error, sets `errno = EINVAL`.

## Dependencies
- `acl_check` semantic validator.

## Integration role
User-facing validation API compatible with typical libc error contracts.

## Risks
- Loses specific semantic reason codes from `acl_check` (only generic `EINVAL` remains).

## Study notes
Use `acl_check` directly when detailed diagnostics are needed.
