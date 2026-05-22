# Research: sources/base-system/acl/man/man3/acl_error.3

## Purpose
Documents Linux-specific `acl_error(3)`, mapping `acl_check` codes to human-readable messages.

## Important symbols/config
- Function: `const char *acl_error(int code)`.
- Recognized codes: `ACL_MULTI_ERROR`, `ACL_DUPLICATE_ERROR`, `ACL_MISS_ERROR`, `ACL_ENTRY_ERROR`.
- Returns `NULL` for unknown code.
- Manpage `Dt` line shows `ACL_CHECK` despite file/function being `acl_error` (minor doc typo).

## Dependencies
- Header: `acl/libacl.h`.
- Upstream producer: `acl_check(3)`.

## Integration role
Error-reporting adapter for tooling/UIs around ACL validation.

## Risks
- Locale-specific wording in messages can affect string-matching logic.

## Study notes
Treat returned text as display data, not a stable machine protocol.
