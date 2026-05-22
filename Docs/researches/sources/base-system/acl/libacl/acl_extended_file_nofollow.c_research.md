# Research: sources/base-system/acl/libacl/acl_extended_file_nofollow.c

## Purpose
Public API wrapper that checks for extended ACLs on a path without following symlinks.

## Important symbols/config
- `acl_extended_file_nofollow(const char *path_p)` delegates to `__acl_extended_file(path_p, lgetxattr)`.

## Dependencies
- Internal helper `__acl_extended_file`.
- `lgetxattr` syscall wrapper.

## Integration role
Security-conscious sibling of `acl_extended_file` for link-aware tooling.

## Risks
- Same xattr-size heuristics and filesystem behavior caveats as shared helper.

## Study notes
Wrapper-level difference is exclusively syscall choice (`getxattr` vs `lgetxattr`).
