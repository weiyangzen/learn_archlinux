# Research: `sources/base-system/bluez/src/shared/asha.c`

## Purpose
Implements shared ASHA (Audio Streaming for Hearing Aids) control helper on top of GATT client APIs. Handles service probing, characteristic discovery, start/stop/status ACP commands, volume write, and twin-device (left/right) coordination via HiSyncId.

## Important Symbols / Configuration
- ASHA characteristic UUID constants: ROPs, ACP, status, volume, LE PSM out.
- Global set tracking: `static struct queue *asha_devices` with `struct bt_asha_set { hisyncid, left, right }`.
- Device lifecycle: `bt_asha_new`, `bt_asha_reset`, `bt_asha_state_reset`, `bt_asha_free`.
- Streaming control:
  - `bt_asha_start` -> ACP start command
  - `bt_asha_stop` -> ACP stop command
  - `bt_asha_status` -> ACP status command (with sibling connection bit)
  - `bt_asha_set_volume` -> volume characteristic write without response
- Probe/discovery path: `bt_asha_attach` + characteristic iteration + reads (`read_rops`, `read_psm`) + notify registration.

## Dependencies
- GATT DB/client helpers: `gatt-db.h`, `gatt-client.h`.
- Shared ATT/util/log/queue primitives.
- Bluetooth UUID conversion helpers and `ASHA_SERVICE` constant (from `lib/bluetooth/uuid.h`).

## Integration Role
- Used by `profiles/audio/asha.c` as low-level transport/protocol helper for hearing-aid profile operations.
- Bridges profile logic to raw GATT characteristics and notification-driven state changes.

## Risks / Observations
- `bt_asha_start`/`bt_asha_stop` return `unsigned int` but propagate negative `int` errors; this can wrap values.
- `audio_status_notify` stores `state_cb_data` using callback-function type instead of `void *`, indicating a type bug.
- `bt_asha_reset` zeroes `hisyncid` before `update_asha_set(..., false)`, which can prevent proper set removal and leave stale pairing state.

## Study Notes
- Probe completion requires both PSM and ROPs (non-zero HiSyncId); attach callback fires only then.
- Twin-device coordination is lightweight: each side pushes STATUS updates to sibling once stream starts/stops.
