# Research: sources/base-system/acl/man/man3/acl_get_qualifier.3

## Purpose
Documents `acl_get_qualifier(3)`, extracting user/group qualifier from ACL entries.

## Important symbols/config
- Function: `void *acl_get_qualifier(acl_entry_t entry_d)`.
- Return type depends on tag: `uid_t*` for `ACL_USER`, `gid_t*` for `ACL_GROUP`.
- Returned qualifier is an independent allocated copy; free with `acl_free`.
- Errors: `EINVAL` for invalid entry or non-qualifier tag, `ENOMEM` allocation failure.

## Dependencies
- Header: `sys/acl.h`.
- Companion APIs: `acl_get_tag_type`, `acl_set_qualifier`.

## Integration role
Essential for enumerating named-user/group ACL entries programmatically.

## Risks
- Void-pointer typing requires strict tag-aware casting.
- Memory leak risk if qualifier copies are not freed.

## Study notes
Call `acl_get_tag_type` first to determine expected qualifier type safely.
