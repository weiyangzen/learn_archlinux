# Research: sources/base-system/bluez/mesh/mesh-io-mgmt.c

## Purpose
Implements the `MESH_IO_TYPE_MGMT` backend that uses Linux Bluetooth MGMT sockets/events for mesh advertising RX/TX. It is the production-oriented IO path when kernel mesh support is available.

## Important Symbols
- `struct mesh_io_private`: backend runtime state (MGMT registrations, TX queue, duplicate filter queue, selected HCI send index).
- `filter_dups()`: deduplicates mesh advertisements within `DUP_FILTER_TIME` (1000 ms).
- `event_device_found()`: MGMT event handler parsing EIR fields and forwarding mesh AD types.
- `send_tx()` / `tx_worker()` / `tx_to()`: queued TX scheduler with support for general, poll, and poll-response timing modes.
- `tx_cancel()`: removes queued items by AD type or payload prefix pattern.
- `ctl_up()` / `read_info_cb()`: controller power/LE/mesh setup sequence.
- `mesh_io_mgmt`: exported `mesh_io_api` vtable.

## Dependencies
- Kernel MGMT API (`bluetooth/mgmt.h`, `src/shared/mgmt.h`), libell queues/timeouts.
- Mesh wrappers: `mesh_mgmt_send/register/unregister()`.
- Shared AD constants: `BT_AD_MESH_*`.

## Integration Role
- Selected by `mesh_io_new()` in `mesh-io.c` when auto-detection picks MGMT.
- Emits inbound packets into generic RX registration path via `process_rx()` callbacks.
- Handles outbound network/provisioning traffic from upper mesh stack via `mesh_io_send()`.

## Risks / Observations
- Global singleton `static struct mesh_io_private *pvt` enforces one instance; multi-instance expansion would require refactor.
- `instant_remaining_ms()` underflow can produce very large delay values if target instant is in the past.
- Active/passive scan switching is TODO-only in `recv_register()/recv_deregister()`.
- Duplicate suppression includes special treatment for provisioning packets; behavior is subtle and timing-sensitive.

## Study Notes
- Controller bootstrap flow: `mesh_mgmt_list` -> `MGMT_OP_READ_INFO` -> LE enable/power -> `MGMT_OP_SET_MESH_RECEIVER`.
- TX pipeline is timer-driven and preempts queue for poll responses (head insertion + instant-based wakeup).
