# Research: `sources/base-system/bluez/profiles/network/bnep.h`

## Purpose
Public header for the network profile BNEP module. Declares session lifecycle, client connect/disconnect callbacks, and server-side attach/delete entry points.

## Important Symbols and Config
- Forward declaration: `struct bnep`.
- Lifecycle: `bnep_init()`, `bnep_cleanup()`, `bnep_new()`, `bnep_free()`.
- Async callback typedefs:
- `bnep_connect_cb(char *iface, int err, void *data)`.
- `bnep_disconnect_cb(void *data)`.
- Connection API: `bnep_connect()`, `bnep_disconnect()`.
- Server API: `bnep_server_add()`, `bnep_server_delete()`.
- Control response helper: `bnep_send_unkown_rsp()` (spelling retained from implementation).

## Dependencies
- Requires BlueZ Bluetooth types (`bdaddr_t`, integer typedefs) from included transitive headers in consumers.
- Consumed by `connection.c`, `manager.c`, and `server.c`.

## Integration Role
Defines the stable contract separating higher-level service logic from low-level BNEP transport/kernel handling.

## Risks and Observations
- Typo in exported function name (`unkown`) is ABI/API-visible and should be treated as frozen unless coordinated refactor is done.
- Header is intentionally minimal; ownership/lifetime semantics are implicit and must be inferred from implementation.

## Study Notes
- Useful entry map:
- client mode: `bnep_new` + `bnep_connect`.
- server mode: `bnep_server_add` after setup packet inspection.
