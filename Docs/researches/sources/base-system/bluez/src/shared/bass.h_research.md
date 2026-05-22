# Research: `sources/base-system/bluez/src/shared/bass.h`

## Purpose
Declares BASS constants, command payload layouts, state/error enums, callback types, and the public BASS session/control API.

## Important Symbols and Config
- Limits and lengths:
  - `NUM_BCAST_RECV_STATES`.
  - `BT_BASS_BCAST_CODE_SIZE`.
  - Encoded Broadcast Source lengths (`BT_BASS_BCAST_SRC_LEN`, subgroup length).
- Error/status constants:
  - Application errors (`BT_BASS_ERROR_*`).
  - PA sync states (`BT_BASS_NOT_SYNCHRONIZED_TO_PA`, etc.).
  - BIG encryption states (`BT_BASS_BIG_ENC_STATE_*`).
- CP opcodes and packed wire structs:
  - `BT_BASS_ADD_SRC`, `BT_BASS_MOD_SRC`, `BT_BASS_SET_BCAST_CODE`, `BT_BASS_REMOVE_SRC`.
  - `bt_bass_*_params` packed payload definitions.
- Public API groups:
  - Session lifecycle: `bt_bass_new/ref/unref/attach/detach`.
  - DB and transport helpers: `bt_bass_add_db`, `bt_bass_send`, `bt_bass_set_att`.
  - Callback registration: session attach/detach, source changes, CP handler extension.
  - Runtime source state mutators (`set/get pa sync`, BIS sync bit updates, encryption state).

## Dependencies
- Relies on BlueZ and Bluetooth address/type declarations (`bdaddr_t`, ATT/GATT types).
- Uses packed structures for over-the-air CP formats.

## Integration Role
- Defines external contract for `bass.c` and any component implementing BASS CP policy.
- Enables pluggable CP handling via `bt_bass_cp_handler_func_t` without exposing internal source storage.

## Risks and Edge Cases
- Flexible-array command structs require strict caller-managed length construction.
- Mixed address encoding (`BT_BASS_ADDR_*`, `BDADDR_LE_*`) requires careful conversion at boundaries.
- API exposes `struct bt_bcast_src` opaquely; mutation must go through helper functions to avoid state drift.

## Study Notes
- Use this header as the on-wire quick reference for CP opcodes and response expectations.
- Pair with `bass.c` parser/validator paths when adding or testing new control logic.
