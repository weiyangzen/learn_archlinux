# Research: sources/base-system/acl/libacl/acl_from_mode.c

## Purpose
Constructs a minimal three-entry ACL from Unix mode bits.

## Important symbols/config
- `acl_from_mode(mode_t mode)` creates entries: `ACL_USER_OBJ`, `ACL_GROUP_OBJ`, `ACL_OTHER`.
- Extracts permission triplets via shifts/masks from `S_IRWXU/G/O`.

## Dependencies
- Internal ACL init/create/free helpers.
- `sys/stat.h` mode constants.

## Integration role
Fallback path when no ACL xattrs exist and compatibility helper for permission-copy code.

## Risks
- Produces only minimal ACL; named users/groups and default ACL semantics are not represented.

## Study notes
Returned ACL is canonical and mask-free by construction.
