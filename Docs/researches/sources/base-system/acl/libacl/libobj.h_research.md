# Research: sources/base-system/acl/libacl/libobj.h

## Purpose
Private generic object utility header for magic-checked handle conversion and memory helpers.

## Important symbols/config
- Conversion macros: `ext2int`, `int2ext`.
- Allocation helpers: `new_var_obj_p`, `realloc_var_obj_p`, `new_obj_p`, `new_obj_p_here`.
- Validation/free helpers: `check_obj_p`, `free_obj_p`.
- `obj_prefix` bitfield (`p_magic`, `p_flags`) and magic constants (`acl_MAGIC`, etc.).

## Dependencies
- `misc.h` for `hidden` visibility and utility macros.
- `stdlib.h`.

## Integration role
Shared infrastructure used by ACL object implementation and string/qualifier helpers.

## Risks
- Pointer arithmetic around prefixed objects is fragile if compiler packing/layout assumptions change.
- Magic-bitfield widths (16 bits) constrain identifier space.

## Study notes
Debug mode enriches `ext2int` checks with typename strings for diagnostics.
