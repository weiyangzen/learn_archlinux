# Research: sources/base-system/acl/man/man3/acl_dup.3

## Purpose
Documents `acl_dup(3)`, deep-copying an ACL object into new working storage.

## Important symbols/config
- Function: `acl_t acl_dup(acl_t acl)`.
- Returns independent copy; free with `acl_free`.
- Errors: `EINVAL` invalid ACL pointer, `ENOMEM` allocation limits.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Commonly paired with mutation APIs to avoid modifying original ACL.

## Integration role
Defensive-copy mechanism for safe transformations and comparisons.

## Risks
- Leak risk if duplicate ACL lifecycle is not handled.

## Study notes
Useful before `acl_calc_mask` when caller needs both pre/post forms.
