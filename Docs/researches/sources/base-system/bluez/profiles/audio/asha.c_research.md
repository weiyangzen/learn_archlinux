# Research: sources/base-system/bluez/profiles/audio/asha.c

## Purpose
Implements BlueZ ASHA source plugin: manages per-device ASHA objects, LE L2CAP CoC transport setup, D-Bus MediaEndpoint exposure, media transport object creation, and profile registration lifecycle.

## Important symbols and config
- Constants:
  - `ASHA_MIN_MTU 163` (2-byte SDU len + 1-byte seq + 20ms G.722 payload minimum).
  - `ASHA_CONNECTION_MTU 512` (overrides unsuitable default 672).
- Core struct `bt_asha_device`:
  - Links shared ASHA core object, `btd_device`, `media_transport`, socket channel, MTUs, and `resume_id` sequence.
- Transport flow:
  - `bt_asha_device_start()` sets LE connection parameters and opens CoC via `asha_connect_socket()`.
  - `connect_cb()` retrieves IMTU/OMTU and starts stream (`bt_asha_start`).
  - `bt_asha_device_stop()` / `bt_asha_device_state_reset()` shut down channel and reset state.
- D-Bus endpoint properties (`MEDIA_ENDPOINT_INTERFACE`):
  - `UUID`, `Side`, `Binaural`, `HiSyncId`, `Codecs`, `Device`, `Transport` (all marked experimental).
- Profile lifecycle:
  - Probe/remove per device (`asha_source_device_probe/remove`).
  - Accept/disconnect hooks (`asha_source_accept/disconnect`) attach to GATT DB/client and manage endpoint registration.
  - Plugin descriptor `asha_source_profile` is LE bearer, UUID `ASHA_PROFILE_UUID`, `experimental = true`.

## Dependencies
- BlueZ core: adapter/device/profile/service/dbus/media/transport modules.
- Shared ASHA stack: `src/shared/asha.*` (via include path and APIs like `bt_asha_attach`, `bt_asha_reset`, `bt_asha_set_volume`).
- LE transport: `btio`, L2CAP/UUID headers.
- GLib + D-Bus helper layers.

## Integration role
Bridges GATT-discovered ASHA capabilities into BlueZ media framework by:
- exposing a remote endpoint object per ASHA device,
- creating a `media_transport` tied to that endpoint,
- and providing FD/MTU/state accessors for streaming machinery.

## Risks and edge cases
- `connect_cb` early-returns on error without explicit cleanup of `conn_data` state transition path; relies on btio callback ownership semantics.
- If MTU query fails, code falls back to defaults and continues; can hide transport mismatches.
- Endpoint registration failures can leave partial state (path allocation ok but interface registration failed) though cleanup paths are present.
- Uses experimental D-Bus properties/API surface; stability may change.

## Study notes
- Good entry points for debugging: `asha_source_accept()` (attach path), `connect_cb()` (CoC setup), and endpoint property getters when UI/service discovery looks wrong.
- `resume_id` is a monotonic operation token useful for correlating async start/stop calls.
