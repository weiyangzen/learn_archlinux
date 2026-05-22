# Research: sources/base-system/acl/libacl/__apply_mask_to_mode.c

## Purpose
Applies ACL mask permissions onto a POSIX mode’s group bits, mainly for ACL-to-mode fallback paths.

## Important symbols/config
- `__acl_apply_mask_to_mode(mode_t *mode, acl_t acl)` compiled only when required ACL APIs exist.
- If ACL has exactly 3 entries, leaves mode unchanged (no mask expected).
- Finds `ACL_MASK` entry and clears `S_IRGRP/S_IWGRP/S_IXGRP` as needed.

## Dependencies
- ACL traversal APIs (`acl_entries`, `acl_get_entry`, `acl_get_tag_type`, `acl_get_permset`, `acl_get_perm`).
- `sys/stat.h` mode flags.

## Integration role
Called in permission-copy fallback logic before chmod/fchmod when setting full ACL fails.

## Risks
- Unexpected ACLs without mask but >3 entries force full group-bit clear and return `1` (degraded behavior).
- Conditional compilation can remove function depending on feature macros.

## Study notes
This is a compatibility bridge between richer ACL semantics and classic Unix mode bits.
