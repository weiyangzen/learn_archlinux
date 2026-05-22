# Research: sources/base-system/bluez/tools/mesh-gatt/gatt.c

## Purpose
Implements mesh GATT transport over BlueZ DBus characteristics, including SAR framing, `AcquireWrite/AcquireNotify`, socket I/O, and dispatch into provisioning/network decoders.

## Important Symbols / Config
- Core globals: `write_io/write_mtu`, `notify_io/notify_mtu`.
- SAR engine: `mesh_gatt_sar` with static reassembly buffer (`gatt_pkt[67]`).
- TX path: `mesh_gatt_write` -> `sock_write` -> segmented GATT header emission.
- RX path: `sock_read` -> `mesh_gatt_sar` -> `prov_data_ready` or `net_data_ready`.
- UUID routing: provisioning out (`2adc`) vs proxy out (`2ade`).

## Dependencies
- BlueZ DBus (`GDBusProxy`), shared `io` wrapper, node/prov/net modules, and util byte-dump helpers.

## Integration Role
Transport adapter that bridges DBus characteristic methods to raw mesh PDU flow.

## Risks
- `mesh_gatt_sar` uses static state, making concurrency/reentrancy unsafe.
- Multiple TODOs around timeout/disconnect behavior per spec section 6.6.
- No implementation for header-declared `mesh_gatt_cleanup`.

## Study Notes
Trace packet lifecycle from `mesh_gatt_write` and `sock_read` before debugging higher-layer parse failures.
