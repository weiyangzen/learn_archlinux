# Research: sources/base-system/acl/libacl/acl_error.c

## Purpose
Maps ACL validation error codes to human-readable localized messages.

## Important symbols/config
- `acl_error(int code)` handles `ACL_MULTI_ERROR`, `ACL_DUPLICATE_ERROR`, `ACL_MISS_ERROR`, `ACL_ENTRY_ERROR`.
- Uses `_()` translation macro.

## Dependencies
- Error-code constants from ACL headers.
- i18n infrastructure through gettext macro.

## Integration role
Diagnostic companion for `acl_check` results.

## Risks
- Unknown codes return `NULL`; callers need null-safe formatting.

## Study notes
This function intentionally does not set `errno`; it is purely descriptive.
