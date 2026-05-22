# Research: sources/base-system/acl/man/man3/acl_calc_mask.3

## Purpose
Documents `acl_calc_mask(3)`, which computes/updates `ACL_MASK` permissions from group-class entries.

## Important symbols/config
- Function: `int acl_calc_mask(acl_t *acl_p)`.
- Mask computed as union of permissions from `ACL_GROUP`, `ACL_GROUP_OBJ`, and `ACL_USER` entries.
- Adds mask if absent; overwrites if present.
- May reallocate ACL working storage and update `*acl_p`.
- Entry order becomes undefined after call.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Library: `libacl`.
- Related validity checks: `acl_check`, `acl_valid`.

## Integration role
Normalization step before serializing or storing ACLs so group-class effective permission behavior is explicit.

## Risks
- Pointer-reallocation semantics require using updated `*acl_p`.
- Consumers relying on stable entry ordering can break.

## Study notes
When modifying ACL programmatically, call this near the end of mutation pipeline, before `acl_set_*`.
