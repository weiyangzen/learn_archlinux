# Research: sources/base-system/acl/libacl/acl_free.c

## Purpose
Implements object destruction for ACL library objects, including full ACL graph cleanup.

## Important symbols/config
- Internal `__acl_free_acl_obj(acl_obj *acl_obj_p)` frees all entry nodes, prealloc block, and ACL object.
- Public `acl_free(void *obj_p)` dispatches by object magic.
- Frees only ACL, qualifier, and string objects; rejects entry/permset standalone frees.

## Dependencies
- `libobj` magic system and object ownership flags.

## Integration role
Primary memory-management endpoint for all allocations returned through ACL APIs.

## Risks
- Caller passing non-owned subobjects (entry/permset) gets `EINVAL` and potential leaks if misunderstood.
- Assumes object header is located immediately before external pointer.

## Study notes
Design enforces ownership boundaries: entries/permsets are owned by their parent ACL entry/ACL.
