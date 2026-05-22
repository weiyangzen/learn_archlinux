# Research: `sources/base-system/bluez/profiles/audio/vcp.c`

## Purpose
Implements BlueZ Volume Control Profile (VCP) plugin integration for LE Audio, including profile registration, per-device VCP session tracking, attach/detach handling, and volume get/set bridge functions used by transport code.

## Important symbols and configuration
- Session model:
  - `struct vcp_data { device, service, vcp }`.
  - Global `struct queue *sessions` keyed by device or `bt_vcp*`.
- Volume bridge API exported to transport layer:
  - `bt_audio_vcp_get_volume(struct btd_device *device)`.
  - `bt_audio_vcp_set_volume(struct btd_device *device, uint8_t volume)`.
- Key callbacks:
  - `vcp_volume_changed`: notifies transport layer via `media_transport_volume_changed`.
  - `vcp_remote_client_attached` / `vcp_remote_client_detached`: manages remote-client-originated sessions.
  - `vcp_ready`: signals service connect completion.
- Profile lifecycle:
  - `vcp_probe`, `vcp_remove`, `vcp_accept`, `vcp_disconnect`.
  - Adapter server hook `vcp_server_probe` adds VCP database.
  - Plugin entrypoints `vcp_init`/`vcp_exit` via `BLUETOOTH_PLUGIN_DEFINE`.
- Flags/config:
  - Compiled under `HAVE_VCP` contract (paired with fallback stubs in `vcp.h`).
  - Profile is marked `.experimental = true`.

## Dependencies
- BlueZ profile/service/device/gatt database APIs.
- Shared VCP stack (`src/shared/vcp.h`) and ATT/GATT client plumbing.
- Transport integration via `transport.h` for propagating volume change events.
- Utility queue helpers and debug logging infrastructure.

## Integration role
- Provides the LE Audio volume control backend used by BAP transport `Volume` property handlers in `transport.c`.
- Connects GATT-based VCP state with MediaTransport D-Bus property notifications by forwarding volume changes to all transports bound to the device.
- Supports both profile-managed service sessions and remote-client-attached sessions.

## Risks and edge cases
- Session uniqueness depends on queue matching; duplicate probe/attach is guarded but still logs hard errors.
- If device lookup by ATT fd fails in `vcp_remote_client_attached`, VCP session cannot be associated and volume propagation is lost.
- `bt_audio_vcp_set_volume` maps boolean result to `0/-EIO`; callers must handle transient transport/service availability (`-ENODEV`).
- Cleanup correctness is critical: missed `vcp_data_remove` can leak session references and stale callbacks.

## Study notes
- Read alongside `transport.c` BAP volume paths to understand end-to-end LE volume behavior.
- For debugging, inspect queue membership transitions in `vcp_data_add/remove` and service user-data wiring.
- Verify plugin registration order and `bt_vcp_register` callback wiring when diagnosing startup issues.
