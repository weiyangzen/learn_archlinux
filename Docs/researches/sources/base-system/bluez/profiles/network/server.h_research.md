# Research: `sources/base-system/bluez/profiles/network/server.h`

## Purpose
Declares network server module entry points for initialization and per-adapter role registration.

## Important Symbols
- `int server_init(gboolean secure);`
- `int server_register(struct btd_adapter *adapter, uint16_t id);`
- `int server_unregister(struct btd_adapter *adapter, uint16_t id);`

## Dependencies
- Depends on GLib boolean type and BlueZ adapter abstraction.
- Implemented by `server.c`, used by `manager.c` in adapter probe/remove callbacks.

## Integration Role
Defines the plugin-facing contract for enabling/disabling PAN server roles on adapters and propagating security mode chosen from config.

## Risks and Observations
- Header does not expose server ownership/registration policy details; D-Bus and SDP effects are implicit and must be learned from implementation.

## Study Notes
- `id` corresponds to BNEP role IDs (`BNEP_SVC_PANU`, `BNEP_SVC_GN`, `BNEP_SVC_NAP`).
