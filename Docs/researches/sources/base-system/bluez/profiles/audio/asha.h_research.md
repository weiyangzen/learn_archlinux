# Research: sources/base-system/bluez/profiles/audio/asha.h

## Purpose
Declares device-level helper API for ASHA (Audio Streaming for Hearing Aids) integration in BlueZ audio profiles.

## Important symbols and config
- Opaque handle: `struct bt_asha_device`.
- Control functions:
  - `bt_asha_device_start`, `bt_asha_device_stop`.
  - `bt_asha_device_state_reset`, `bt_asha_device_device_get_resume_id`.
- State/transport accessors:
  - `bt_asha_device_get_render_delay`, `bt_asha_device_get_state`.
  - `bt_asha_device_get_fd`, `bt_asha_device_get_omtu`, `bt_asha_device_get_imtu`.
- Volume APIs:
  - `bt_asha_device_get_volume`, `bt_asha_device_set_volume`.

## Dependencies
- Includes `src/shared/asha.h` for low-level ASHA types (`bt_asha_cb_t`, state enum).
- Uses `<stdbool.h>`, `<stdint.h>`.

## Integration role
Serves as the small public boundary between `profiles/audio/asha.c` implementation and other audio/media transport code that needs to start/stop ASHA streams and query transport/session properties.

## Risks and edge cases
- Header exposes direct FD access; consumers must obey lifecycle guarantees from implementation (FD invalid after stop/reset/disconnect).
- Typo-like name `bt_asha_device_device_get_resume_id` suggests historical API evolution; call sites must use exact symbol.

## Study notes
- The API is intentionally thin; most behavior and state machine details live in shared ASHA core and `asha.c` plugin glue.
