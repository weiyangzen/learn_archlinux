# Research: sources/base-system/acl/man/man3/acl_set_file.3

## Purpose
Documents `acl_set_file(3)`, applying access/default ACLs by pathname.

## Important symbols/config
- Function: `int acl_set_file(const char *path_p, acl_type_t type, acl_t acl)`.
- `type` controls target ACL namespace: access vs default.
- Access ACL must be valid; default ACL may be valid or empty.
- Linux extension: empty default ACL input removes existing default ACL (compat with `acl_get_file` empty return).
- Requires owner or `CAP_FOWNER`.

## Dependencies
- Header: `sys/acl.h`.
- Related APIs: `acl_get_file`, `acl_set_fd`, `acl_delete_def_file`, `acl_valid`.

## Integration role
Primary pathname ACL write API across administration and tooling workflows.

## Risks
- Many operational error paths (path resolution, privilege, fs support/capacity, non-directory default ACL target).
- Ambiguity between invalid ACL and unsupported ACL type if error handling is weak.

## Study notes
For default ACL cleanup, either use empty default ACL here or explicit `acl_delete_def_file`.
