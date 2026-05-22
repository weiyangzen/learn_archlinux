# Research: sources/base-system/bluez/src/shared/gap.h

## Purpose
Declares GAP helper API for creating controller-scoped context, readiness callback registration, and identity key/address setters.

## Important Symbols and Config
- Address type constants: `BT_GAP_ADDR_TYPE_BREDR`, `LE_PUBLIC`, `LE_RANDOM`.
- Lifecycle: `bt_gap_new_default/new_index`, `bt_gap_ref/unref`.
- Callback types: `bt_gap_ready_func_t`, `bt_gap_destroy_func_t`.
- Data setters: `bt_gap_set_static_addr`, `bt_gap_set_local_irk`, `bt_gap_add_peer_irk`.

## Dependencies
- Standard bool/uint headers.
- Implemented in `gap.c` using BlueZ mgmt backend.

## Integration Role
Public-facing minimal GAP utility surface used by higher adapter/bootstrap code.

## Risks
- Header presents synchronous-looking setters even though readiness is async and mgmt-dependent.

## Study Notes
- API is intentionally small; it mostly captures identity material and readiness signal.
