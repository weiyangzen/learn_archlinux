# Research: sources/base-system/acl/libacl/__libobj.c

## Purpose
Implements low-level object lifecycle and type-checking primitives used by all internal ACL object wrappers.

## Important symbols/config
- Allocation: `__acl_new_var_obj_p`, `__acl_new_obj_p_here`.
- Destruction: `__acl_free_obj_p` with `OBJ_MALLOC_FLAG` ownership rule.
- Validation: `__acl_check_obj_p`, `__acl_ext2int_and_check` (debug and non-debug forms).
- Object prefix carries magic+flags.

## Dependencies
- `libobj.h` object metadata/macros.
- `errno` for `EINVAL` on type/handle mismatch.

## Integration role
Backbone for `ext2int`/`int2ext` conversions, memory ownership, and pointer safety across the library.

## Risks
- Relies on pointer arithmetic conventions (`((obj_prefix*)ext)-1`) that break if object layout changes.
- Double-free or invalid handles are mostly detected via magic checks, but memory corruption can bypass safeguards.

## Study notes
The design gives C code a lightweight RTTI-like mechanism via 16-bit magic identifiers.
