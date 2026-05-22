# vcp.h Research

## Purpose
Public interface for BlueZ VCP session/object management and volume operations.

## Important Symbols and Config
- Role constants: `BT_VCP_RENDERER`, `BT_VCP_CONTROLLER`.
- Volume CP opcode constants (relative up/down, mute/unmute, absolute set).
- Opaque `struct bt_vcp` and callback types for lifecycle/debug/volume updates.
- API surface:
  - Object/session: `bt_vcp_new`, `bt_vcp_ref/unref`, `bt_vcp_attach/detach`.
  - DB setup: `bt_vcp_add_db`.
  - Volume ops: `bt_vcp_get_volume`, `bt_vcp_set_volume`, `bt_vcp_set_volume_callback`.
  - Debug/user data: `bt_vcp_set_debug`, `bt_vcp_set_user_data`.
  - Registration hooks for attach/detach events across sessions.

## Dependencies
- `src/shared/io.h` (forward ecosystem), integer/bool headers.

## Integration Role
Defines the profile-facing contract consumed by other BlueZ components implementing volume-related behavior.

## Risks and Edge Cases
- Opcode macro `BT_VCP_SET_ABOSULTE_VOL` contains a spelling typo in identifier; callers must use exact macro name as declared.

## Study Notes
- API is intentionally small; most complexity sits in `vcp.c` internals.
