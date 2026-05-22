# tmap.h Research

## Purpose
Declares shared TMAP roles, constants, and object APIs.

## Important Symbols and Config
- Role bit definitions: `BT_TMAP_ROLE_CG/CT/UMS/UMR/BMS/BMR`, combined mask `BT_TMAP_ROLE_MASK`.
- String constants for role tokens (`"cg"`, `"ct"`, etc.).
- `BT_TMAP_ROLE_LIST(role)` macro for iterating all role bits.
- Lifecycle APIs: `bt_tmap_attach`, `bt_tmap_find`, `bt_tmap_add_db`, `bt_tmap_ref/unref`.
- Debug callback configuration via `bt_tmap_set_debug`.

## Dependencies
- `<inttypes.h>`, `<stdbool.h>`, and external GATT forward types.

## Integration Role
Defines stable profile-facing contract for TMAP handling in higher layers.

## Risks and Edge Cases
- Header exposes role as `uint16_t`; callers should always apply/expect `BT_TMAP_ROLE_MASK` semantics.

## Study Notes
- Role-list macro is useful for table generation and validation helpers.
