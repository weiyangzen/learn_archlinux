# Group Research: group-000794-f932b82324b1

## Scope summary
This group covers the BlueZ `obexd/client` stack for client-side OBEX session management, transport/driver registries, and profile modules (OPP, FTP, PBAP, MAP, BIP, SYNC), plus MAP event notification bridge (`mns` plugin + `map-event`).

## Architecture highlights
- `manager.c` exposes `org.bluez.obex.Client1` and loads modules.
- `session.c` + `transfer.c` form the common execution engine (queue, connection, transfer lifecycle, D-Bus objects).
- `transport.c`/`bluetooth.c` provide transport abstraction and concrete Bluetooth backend with SDP attribute access.
- Profile drivers (`opp/ftp/pbap/map/bip/sync`) register via `driver.c` and attach per-session interfaces.
- MAP notifications are handled out-of-band by `mns.c` and routed through `map-event.c` to MAP session handlers.

## Notable cross-cutting risks
- Several modules rely on main-loop single-thread assumptions around global GSList registries.
- Error propagation is often generic `.Failed`, reducing diagnosis detail for clients.
- Complex async teardown/order interactions exist in PBAP registration and session/transfer cancellation flows.
- Potential identifier serialization bug in PBAP `u128_to_string()` implementation.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/obexd/client/bip-common.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/bip-common.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/bip.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/bip.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/bluetooth.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/bluetooth.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/driver.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/driver.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/ftp.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/ftp.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/manager.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/manager.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/map-event.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/map-event.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/map.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/map.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/mns.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/opp.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/opp.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/pbap.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/pbap.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/session.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/session.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/sync.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/sync.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/transfer.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/transfer.h_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/transport.c_research.md`
- `Docs/researches/sources/base-system/bluez/obexd/client/transport.h_research.md`
