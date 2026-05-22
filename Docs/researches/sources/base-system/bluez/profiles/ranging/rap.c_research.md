# Research: `sources/base-system/bluez/profiles/ranging/rap.c`

## Purpose
`rap.c` is the BlueZ profile/plugin integration layer for RAP (Ranging Profile). It binds RAP lifecycle to BlueZ device/service hooks, creates RAP instances per device, and coordinates shared adapter-level HCI access with per-device RAP HCI state machines.

## Important Symbols And Config
- `struct rap_adapter_data`: adapter-scoped shared resources (`struct bt_hci *hci`, `ref_count`), enabling one raw HCI channel per adapter.
- `struct rap_data`: device/session-scoped RAP context (`device`, `service`, `rap`, `ready_id`, `adapter_data`, `hci_sm`).
- `sessions` queue: tracks active RAP sessions (`struct rap_data`).
- `adapter_list` queue: tracks adapter-level shared HCI holders.
- Adapter helpers:
  - `rap_adapter_data_find/new/ref/unref`
  - creates raw HCI via `bt_hci_new_raw_device(hci_index)` and ref-counts usage.
- Session lifecycle:
  - `rap_probe` allocates `rap_data`, creates `bt_rap`, acquires shared adapter HCI, attaches per-device HCI SM via `bt_rap_attach_hci(...)`.
  - `rap_accept` attaches RAP to GATT client (`bt_rap_attach`) and maps BLE handle to HCI SM via `bt_rap_set_conn_handle`.
  - `rap_remove`/`rap_data_remove` detach state machine and unref shared adapter HCI.
- BlueZ profile registration:
  - `static struct btd_profile rap_profile` with `.device_probe/.device_remove/.accept/.connect/.disconnect/.adapter_probe` and `.experimental = true`.
  - plugin entry: `BLUETOOTH_PLUGIN_DEFINE(rap, ...)`.
- Runtime config dependency from daemon defaults:
  - `btd_opts.defaults.bcs.role`
  - `btd_opts.defaults.bcs.cs_sync_ant_sel`
  - `btd_opts.defaults.bcs.max_tx_power`

## Dependencies
- BlueZ core/profile APIs: `src/plugin.h`, `src/profile.h`, `src/device.h`, `src/adapter.h`, `src/service.h`, `src/btd.h`.
- GATT/ATT and shared infra: `src/shared/{queue,att,gatt-db,gatt-client,util,rap}.h`, `attrib/att.h`, `gdbus`.
- Bluetooth stack primitives: `bluetooth/{bluetooth,l2cap,uuid}.h`.

## Integration Role
- Acts as the bridge between BlueZ profile manager and RAP shared implementation (`src/shared/rap.*`).
- Owns plugin-level orchestration: creation/teardown, callbacks (`rap_attached`, `rap_detached`, `rap_ready`), service-user-data wiring, and adapter/device resource scoping.
- Delegates detailed LE CS HCI event parsing/processing to `rap_hci.c` via `bt_rap_attach_hci` and connection-handle mapping APIs.

## Risks / Observations
- Global queues (`sessions`, `adapter_list`) are module-static and assume serialized access from BlueZ main loop; concurrency assumptions are implicit.
- `rap_accept` depends on resolving connection handle through `bt_hci_get_conn_handle`; failure is logged but service still completes connecting, which may lead to partial functionality.
- State cleanup appears careful (detach HCI SM before unref RAP/shared HCI), but lifecycle correctness is sensitive to callback ordering.
- `rap_attached` can create `rap_data` from ATT fd lookup path independent from probe path; duplicated session paths rely on queue checks to avoid double-add.

## Study Notes
- Resource model is two-tiered by design:
  - adapter-level raw HCI channel (shared, ref-counted)
  - device-level RAP + CS state machine.
- This file is the right starting point for understanding where RAP is activated in BlueZ and how per-device state enters/leaves the system.
