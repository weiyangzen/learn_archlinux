# Research: `sources/base-system/bluez/src/shared/asha.h`

## Purpose
Declares ASHA shared control structures and API used by BlueZ profile layer for hearing-aid streaming control.

## Important Symbols / Configuration
- `enum bt_asha_state_t`: `ASHA_STOPPED`, `ASHA_STARTING`, `ASHA_STARTED`.
- Callback types:
  - `bt_asha_cb_t` for command/status completion
  - `bt_asha_attach_cb_t` for attach/probe completion
- `struct bt_asha`: stores gatt client/db references, characteristic handles, capabilities, HiSyncId, render delay, codec IDs, volume, state/callback pointers.
- `struct bt_asha_set`: grouping left/right device pointers by shared HiSyncId.
- API: `bt_asha_new/reset/state_reset/free`, `bt_asha_start/stop`, `bt_asha_set_volume`, `bt_asha_attach`.

## Dependencies
- Forward references to `struct bt_gatt_client`, `struct gatt_db`, `struct gatt_db_attribute`.
- Standard bool/int types.

## Integration Role
- Primary interface consumed by `profiles/audio/asha.c` to drive attach and stream control lifecycle.

## Risks / Observations
- Header embeds a bare `#` line (null preprocessor directive). It is legal but unusual and easy to misread as accidental artifact.
- API uses opaque pointers for external objects; lifetime contracts must follow implementation expectations.

## Study Notes
- Struct fields are intentionally public within shared subsystem (not opaque) to keep profile-side orchestration simple.
