# Research: sources/base-system/bluez/mesh/mesh-mgmt.c

## Purpose
Wrapper around BlueZ MGMT control channel for controller discovery and mesh feature probing.

## Important Symbols
- `struct mesh_controler`: tracks per-HCI index, mesh support, power status.
- `mesh_mgmt_list()`: initializes MGMT, requests controller index list, reports via callback.
- `read_info_cb()`: checks LE support/power state and triggers mesh experimental feature enable.
- `set_exp_feat_param_mesh`: mesh UUID payload for `MGMT_OP_SET_EXP_FEATURE`.
- `features_cb()`: checks if kernel mesh feature op is supported.
- wrappers: `mesh_mgmt_send`, `mesh_mgmt_register`, `mesh_mgmt_unregister`.

## Dependencies
- `src/shared/mgmt.h` request/notify API and Linux `bluetooth/mgmt.h` opcodes/events.
- libell queue management.

## Integration Role
- Used by mesh IO auto-selection and MGMT backend to discover/monitor suitable HCI controllers.

## Risks / Observations
- Global state (`mgmt_mesh`, `ctl_list`, callback pointers) is process-wide and non-reentrant.
- Typo in `struct mesh_controler` naming and minor error text typo do not affect behavior but reduce readability.
- `index_removed()` re-issues `READ_INFO` instead of direct deletion logic; behavior relies on callback failure path.

## Study Notes
- This module is the abstraction layer allowing mesh stack to avoid direct MGMT plumbing in higher modules.
