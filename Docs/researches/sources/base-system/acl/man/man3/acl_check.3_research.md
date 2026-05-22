# Research: sources/base-system/acl/man/man3/acl_check.3

## Purpose
Documents Linux-specific `acl_check(3)` validation with detailed positive error codes.

## Important symbols/config
- Function: `int acl_check(acl_t acl, int *last)`.
- Validation rules: required singleton entries (`ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`), optional singleton `ACL_MASK`, unique qualifiers for `ACL_USER`/`ACL_GROUP`.
- Positive result codes: `ACL_MULTI_ERROR`, `ACL_DUPLICATE_ERROR`, `ACL_MISS_ERROR`, `ACL_ENTRY_ERROR`.
- Optional `last` output gives failing entry index.

## Dependencies
- Header: `acl/libacl.h`.
- Companion translator: `acl_error(3)`.

## Integration role
Developer-facing diagnostics API that complements boolean-style `acl_valid(3)`.

## Risks
- Non-portable Linux extension; portability assumptions can fail on non-libacl environments.
- Callers may mis-handle positive invalid codes as success if only checking `errno`.

## Study notes
Prefer `acl_check` when surfacing actionable validation errors to users/tools.
