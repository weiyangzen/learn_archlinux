# Group Research: group-000765-203606ef721d

## Scope Summary
This group covers BlueZ BtIO transport abstraction files under `sources/base-system/bluez/btio/`:
- `btio.c`: full implementation of async Bluetooth socket setup/get/set/listen/connect across L2CAP, RFCOMM, SCO, and ISO.
- `btio.h`: exported API contract (options, enums, callbacks, function prototypes).

## Cross-File Observations
- `btio.h` defines the varargs option surface; `btio.c` is the sole interpreter and enforcer of option validity per protocol.
- Design centers on GLib event-loop integration (`GIOChannel` watches) with low-level Linux Bluetooth socket options.
- Backward compatibility is explicit in `btio.c` via fallbacks for older kernels lacking newer Bluetooth sockopts.
- ISO support is integrated alongside legacy transports, including QoS, BASE, and broadcast BIS/SID handling.

## Per-File Research Docs
- `Docs/researches/sources/base-system/bluez/btio/btio.c_research.md`
- `Docs/researches/sources/base-system/bluez/btio/btio.h_research.md`
