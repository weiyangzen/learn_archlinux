# Research: sources/base-system/acl/libacl/libacl.h

## Purpose
Central private header defining internal ACL object model, macros, and private function prototypes.

## Important symbols/config
- Object types: `acl_obj`, `acl_entry_obj`, `acl_permset_obj`, `qualifier_obj`.
- Structure layout for internal entries and legacy external `struct __acl`.
- Utility macros:
  - Field aliases (`etag`, `eperm`, `eid`, `aused`, etc.).
  - `init_acl_entry_obj` default initialization.
  - `FOREACH_ACL_ENTRY` ring traversal.
- Declares hidden internal helpers (`__acl_reorder_*`, `__acl_init_obj`, `__acl_to_any_text`, `__acl_apply_mask_to_mode`).

## Dependencies
- Public ACL headers (`sys/acl.h`, `acl/libacl.h`).
- `libobj.h` object/magic framework.
- `config.h` feature and visibility macros.

## Integration role
Defines the ABI contract between all `libacl/*.c` internal compilation units.

## Risks
- Heavy macro aliasing can obscure actual storage fields during debugging.
- `ENOATTR`/`ENODATA` compatibility remapping may hide platform-specific errno distinctions.

## Study notes
Understanding this header is prerequisite for tracing pointer conversions and ring-list invariants across the codebase.
