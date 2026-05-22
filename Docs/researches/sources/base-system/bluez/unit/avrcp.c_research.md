# Research: `sources/base-system/bluez/unit/avrcp.c`

## Purpose
Implements BlueZ Android HAL-facing AVRCP service bridge: device/session lifecycle, SDP discovery/record registration, incoming AVCTP accept/connect flows, and mapping between HAL IPC commands/events and `avrcp-lib` APIs.

## Important symbols and configuration
- Global service state: `devices` list, `server` listen channel, `record_tg_id`, `record_ct_id`, `hal_ipc`.
- Device model: `struct avrcp_device` with remote address, version/features, active session, request queue.
- Request tracking: `struct avrcp_request` + `push_request`/`pop_request` for matching asynchronous HAL responses to AVRCP transactions.
- IPC handlers: `cmd_handlers[]` cover play status, element attributes text, notification replies, and set volume; several player-setting ops currently return failure stubs.
- SDP records built by `avrcp_tg_record()` and `avrcp_ct_record()` for target/controller roles.

## Dependencies
- btio connection/listen primitives.
- SDP client/record APIs and adapter record management.
- HAL IPC message structs (`hal-msg.h`, `ipc-common.h`) and BlueZ utility conversion helpers.
- `avrcp-lib` for protocol-level operations.

## Integration role
- Entry point for HAL service registration (`bt_avrcp_register`) and teardown (`bt_avrcp_unregister`).
- Coordinates inbound/outbound ACL-side AVRCP connectivity with service discovery and session setup.
- Converts protocol events to HAL notifications (e.g., passthrough keys, volume changes, metadata queries).

## Risks and edge cases
- Request matching is queue-based and keyed by PDU/event; unexpected ordering or duplicate notifications can mis-correlate.
- Several HAL operations are intentionally unimplemented and always fail, reducing functional coverage.
- Some memory cleanup in error paths is delicate (device removal vs free vs active IO references).
- Feature gating depends on SDP version parsing; malformed or missing records force reduced capabilities.

## Study notes
- Start with `bt_avrcp_register`/`confirm_cb`/`search_cb` to understand connect path.
- Follow `handle_*` IPC functions for HAL-to-AVRCP direction and `control_ind/cfm` callbacks for opposite direction.
- `avrcp_device_add_session` is the key “wiring” function for session, callbacks, uinput, and feature notifications.
