# Research: sources/base-system/acl/man/man3/acl_extended_file.3

## Purpose
Documents Linux-specific `acl_extended_file(3)` and `acl_extended_file_nofollow(3)` path-based ACL extension checks.

## Important symbols/config
- Functions: `int acl_extended_file(const char *path_p)`, `int acl_extended_file_nofollow(const char *path_p)`.
- `acl_extended_file` returns `1` for extended access ACL or directory default ACL.
- `_nofollow` inspects link object itself; symbolic links are expected to fail since they carry no ACL.
- Path-related errors: `EACCES`, `ENAMETOOLONG`, `ENOENT`, `ENOTDIR`, `ENOTSUP`.

## Dependencies
- Header: `acl/libacl.h`.
- Related reads: `acl_get_file`; syscall context from `access(2)`.

## Integration role
Filesystem walk predicate for ACL-awareness checks without full ACL retrieval.

## Risks
- Symlink semantics differ between follow and nofollow variants.
- `1` conflates extended access ACL and default ACL presence.

## Study notes
Use with explicit type/context checks when reporting whether access ACL vs default ACL caused the positive result.
