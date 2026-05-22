# Research: sources/base-system/acl/man/man3/acl_get_file.3

## Purpose
Documents `acl_get_file(3)`, retrieving access/default ACL by pathname and ACL type.

## Important symbols/config
- Function: `acl_t acl_get_file(const char *path_p, acl_type_t type)`.
- `type` values: `ACL_TYPE_ACCESS`, `ACL_TYPE_DEFAULT`.
- For directories without default ACL, `ACL_TYPE_DEFAULT` yields empty ACL object.
- Extensive path/permission/fs error surface (`EACCES`, `ENOENT`, `ENOTSUP`, etc.).

## Dependencies
- Header: `sys/acl.h`.
- Pairs with `acl_set_file`, `acl_free`.

## Integration role
Primary path-based ACL fetch API for tooling and scripts.

## Risks
- Confusing “empty ACL” (valid result) with retrieval failure.
- Type/path mismatches produce hard errors.

## Study notes
Always distinguish NULL-return failure from non-NULL empty ACL when requesting default ACLs.
