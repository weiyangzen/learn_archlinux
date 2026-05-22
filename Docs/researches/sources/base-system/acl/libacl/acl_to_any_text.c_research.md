# Research: sources/base-system/acl/libacl/acl_to_any_text.c

## Purpose
Public wrapper exposing flexible ACL text formatting options.

## Important symbols/config
- `acl_to_any_text(acl_t acl, const char *prefix, char separator, int options)`.
- Delegates entirely to `__acl_to_any_text(..., len_p=NULL, suffix=NULL, options)`.

## Dependencies
- Internal formatter implementation.

## Integration role
Convenience API for custom single-line or custom-delimiter ACL rendering.

## Risks
- All formatting limitations/behavior inherited from internal formatter.

## Study notes
No additional validation beyond delegated path.
