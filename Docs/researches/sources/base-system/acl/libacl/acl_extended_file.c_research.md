# Research: sources/base-system/acl/libacl/acl_extended_file.c

## Purpose
Public API wrapper that checks for extended ACLs on a path while following symlinks.

## Important symbols/config
- `acl_extended_file(const char *path_p)` delegates to `__acl_extended_file(path_p, getxattr)`.

## Dependencies
- Internal helper `__acl_extended_file`.
- `getxattr` syscall wrapper.

## Integration role
User-facing convenience API; keeps logic centralized and consistent with nofollow variant.

## Risks
- Symlink-following semantics may be surprising in security-sensitive contexts.

## Study notes
Nearly all behavior is inherited from the shared internal helper.
