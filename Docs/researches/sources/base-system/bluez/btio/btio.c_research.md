# Research: sources/base-system/bluez/btio/btio.c

## Purpose
`btio.c` is BlueZ's GLib-oriented socket helper implementation for Bluetooth transports. It wraps Linux Bluetooth socket setup, option parsing, async connect/accept/listen orchestration, and typed get/set accessors behind a unified `BtIOOption` varargs API.

## Important Symbols and Configuration
- `BtIOType` (`BT_IO_L2CAP`, `BT_IO_RFCOMM`, `BT_IO_SCO`, `BT_IO_ISO`) drives protocol-specific behavior.
- `struct set_opts` is the normalized option accumulator used by `parse_set_opts` and `create_io`.
- Async watch callbacks:
- `server_cb` handles inbound accept on listeners.
- `connect_cb` reports non-blocking connect completion.
- `accept_cb` handles deferred setup acceptance flow.
- Public API implementations:
- `bt_io_connect`, `bt_io_listen`, `bt_io_accept`, `bt_io_bcast_accept`, `bt_io_set`, `bt_io_get`, `bt_io_error_quark`.
- Protocol option setters/getters:
- L2CAP: `l2cap_set`, `l2cap_get`, `set_l2opts`, LE MTU/mode fallbacks.
- RFCOMM: `rfcomm_set`, `rfcomm_get`.
- SCO: `sco_set`, `sco_get`.
- ISO: `iso_set_qos`, `iso_set_base`, `iso_get`, broadcast SID/BIS handling.
- Error policy: `ERROR_FAILED` macro maps `errno` into `GError` with `BT_IO_ERROR` quark.
- Defaults in `parse_set_opts`:
- type defaults to SCO.
- defer timeout defaults to `30` seconds.
- source/destination address type defaults to `BDADDR_BREDR`.
- `imtu` default is `-1` (do not override unless requested).

## Dependencies
- GLib: `GIOChannel`, main-loop watches (`g_io_add_watch_full`), memory/error utilities.
- Linux Bluetooth headers and socket options:
- `bluetooth.h`, `l2cap.h`, `rfcomm.h`, `sco.h`, `iso.h`.
- Uses `getsockopt`/`setsockopt` on `SOL_BLUETOOTH`, protocol layers, and `SO_PRIORITY`.
- Relies on kernel support variance (fallbacks for legacy kernels lacking newer opts like `BT_SECURITY`, `BT_RCVMTU`, `BT_MODE`).

## Integration Role
- Serves as the transport abstraction layer used by higher BlueZ components that want asynchronous, protocol-agnostic channel setup.
- Unifies policy across BR/EDR and LE/ISO paths while still exposing low-level controls (security level, MTU, central/master bit, defer setup, PHY, QoS/base).
- Converts varargs option lists into transport-specific socket lifecycles:
- create socket -> bind -> configure -> listen/connect -> install watch callbacks.

## Risks and Edge Cases
- Varargs contract is strict; wrong option/value type or ordering can cause runtime misuse.
- `parse_set_opts` accepts ISO broadcast BIS list length from caller; invalid `bc_num_bis` could lead to unsafe `memcpy` assumptions if caller violates expected bounds.
- Some error paths return after `setsockopt` failure without unref/close symmetry in callers (reviewed paths mostly close via `create_io` fail label, but API users must still manage channel refs carefully).
- Kernel capability differences are handled, but behavior may vary by kernel version (e.g., fallback from `BT_SECURITY` to LM flags, LE MTU/mode probing behavior).
- `bt_io_bcast_accept` mutates binding for BIS selection and expects initial `read` handshake semantics; misuse can stall acceptance logic.

## Study Notes
- Read order for onboarding:
1. `parse_set_opts` to understand option semantics and defaults.
2. `create_io` for protocol branching and setup pipeline.
3. `bt_io_connect`/`bt_io_listen` plus callbacks for async lifecycle.
4. `*_get`/`*_set` helpers for per-protocol socket option mapping.
- A key design pattern is graceful compatibility fallback when newer Bluetooth socket options are absent.
- `BT_IO_MODE_ISO` in options implicitly upgrades address types from BR/EDR to LE public when still defaulted.
