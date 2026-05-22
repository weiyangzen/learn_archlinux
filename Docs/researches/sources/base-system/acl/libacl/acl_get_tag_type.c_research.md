# Research: sources/base-system/acl/libacl/acl_get_tag_type.c

## Purpose
Reads the tag type of an ACL entry.

## Important symbols/config
- `acl_get_tag_type(acl_entry_t entry_d, acl_tag_t *tag_type_p)`.
- Writes `entry_obj_p->etag` after handle and output-pointer checks.

## Dependencies
- Internal entry conversion.

## Integration role
Small but heavily used accessor in validation, formatting, and client-side ACL walkers.

## Risks
- No normalization; returns raw internal tag value even if entry is currently invalid/undefined.

## Study notes
Consistent with POSIX API behavior: output-parameter based.
