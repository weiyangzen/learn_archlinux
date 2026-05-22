# Research: sources/base-system/acl/man/man3/acl_free.3

## Purpose
Documents `acl_free(3)`, the memory-release function for ACL-allocated objects.

## Important symbols/config
- Function: `int acl_free(void *obj_p)`.
- Accepts ACL object pointers, qualifier copies, and text buffers from `acl_to_text`/`acl_to_any_text`.
- Error: `EINVAL` for invalid object pointer.

## Dependencies
- Header: `sys/acl.h`.
- Completes lifecycle for many allocators: `acl_init`, `acl_dup`, `acl_get_*`, `acl_from_text`, `acl_copy_int`, `acl_to_*`.

## Integration role
Single deallocation contract across multiple ACL object types.

## Risks
- Misidentifying pointer provenance can cause invalid free attempts.

## Study notes
In this API family, always track ownership and call `acl_free` exactly once per allocated object.
