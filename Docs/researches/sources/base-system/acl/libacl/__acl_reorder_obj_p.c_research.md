# Research: sources/base-system/acl/libacl/__acl_reorder_obj_p.c

## Purpose
Maintains canonical ACL entry order, both incrementally (`__acl_reorder_entry_obj_p`) and bulk (`__acl_reorder_obj_p`).

## Important symbols/config
- Comparator `__acl_entry_p_compare` sorts by `etag`, then qualifier ID.
- `__acl_reorder_entry_obj_p` removes and reinserts one ring-node when entry is valid.
- `__acl_reorder_obj_p` builds pointer vector on stack (`alloca`), `qsort`s, then relinks ring.

## Dependencies
- Internal ring-list representation (`eprev`, `enext`, `FOREACH_ACL_ENTRY`).
- `qsort` and `alloca`.

## Integration role
Ensures deterministic ACL semantics for validation, compare, serialization, and mask computation.

## Risks
- Uses `alloca` proportional to entry count; very large ACLs could stress stack.
- Relink logic assumes ring integrity; corrupted ring would cascade failures.

## Study notes
Single-entry reorder intentionally skips incomplete entries (undefined tag/qualifier) to support gradual API mutation.
