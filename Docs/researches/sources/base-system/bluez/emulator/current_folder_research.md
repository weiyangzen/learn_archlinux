# Folder Research: sources/base-system/bluez/emulator

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 20
- Recursive files: 20
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/emulator/b1ee.c`

- Status: `OK`
- `b1ee` is a BlueZ emulator utility that bridges local `/dev/vhci` HCI traffic to a remote TCP server and optional sniffer channel (`0xb1ee`/`0xb1ef` default ports). It enables remote Bluetooth controller testing over...
- - `main()`: parses `--port` / `--sniffer-port`, connects to remote endpoints, enables sniffer, opens `/dev/vhci`, wires event loop handlers.

### `sources/base-system/bluez/emulator/btdev.c`

- Status: `OK`
- Core BlueZ emulator controller engine. Implements a virtual HCI controller with BR/EDR, LE, extended advertising, periodic advertising, ISO/CIS/BIS/BIG flows, and vendor opcodes. It parses incoming H4 packets, execute...
- - Global registry:

### `sources/base-system/bluez/emulator/btdev.h`

- Status: `OK`
- Public interface for BlueZ emulator virtual controller objects (`struct btdev`). It defines controller types, callback contracts, command response helpers, and control/inspection APIs used by emulator frontends.
- - Controller lifecycle:

### `sources/base-system/bluez/emulator/bthost.c`

- Status: `OK`
- Core emulated Bluetooth host stack endpoint for BlueZ emulator tests. It serializes outgoing HCI/L2CAP/RFCOMM/SCO/ISO traffic, parses incoming H4 packets/events, and drives connection/security control flows.
- - `struct bthost`, `struct btconn`, `struct l2conn`, `struct rcconn`: primary runtime state.

### `sources/base-system/bluez/emulator/bthost.h`

- Status: `OK`
- Public API for the emulator host abstraction (`bthost`) used by test harnesses and emulator glue code.
- - Lifecycle: `bthost_create`, `bthost_destroy`, `bthost_start`.

### `sources/base-system/bluez/emulator/hciemu.c`

- Status: `OK`
- Builds a full emulator instance by combining one VHCI controller and one or more client host/device pairs; manages event loops, debug forwarding, and hook plumbing.
- - Core structs: `struct hciemu`, `struct hciemu_client`.

### `sources/base-system/bluez/emulator/hciemu.h`

- Status: `OK`
- External interface for constructing and controlling composite Bluetooth emulator instances.
- - Type selection enum: `HCIEMU_TYPE_*` includes legacy and 5.0/5.2/6.0-capable variants.

### `sources/base-system/bluez/emulator/hfp.c`

- Status: `OK`
- Minimal standalone HFP gateway test client connecting to an abstract UNIX socket (`\0hfp-headset`) and echoing AT-command handling behavior.
- - `open_connection`: opens abstract UNIX stream socket and wraps fd in `hfp_gw`.

### `sources/base-system/bluez/emulator/le.c`

- Status: `OK`
- Implements an LE-only controller emulator: VHCI command endpoint + synthetic over-the-air behavior via `bt_phy` broadcast abstraction.
- - `struct bt_le`: full LE controller state, capabilities, filter lists, privacy list, scan cache, timers.

### `sources/base-system/bluez/emulator/le.h`

- Status: `OK`
- Tiny public interface for LE controller emulator object lifetime management.
- - `struct bt_le` opaque type.

### `sources/base-system/bluez/emulator/main.c`

- Status: `OK`
- CLI entrypoint for `btvirt` emulator process; parses options and creates selected emulator backends (VHCI, serial PTY, UNIX/TCP servers, LE test controllers).
- - Option parsing via `getopt_long`, including `-l/-L/-B/-A/-U/-S/-s/-t`.

### `sources/base-system/bluez/emulator/phy.c`

- Status: `OK`
- Implements a lightweight pseudo-physical broadcast bus over UDP for emulator nodes, carrying typed frames with sender IDs.
- - `BT_PHY_PORT` fixed at `45023`.

### `sources/base-system/bluez/emulator/phy.h`

- Status: `OK`
- Public contract for pseudo-PHY transport layer used by emulator modules.
- - Opaque `struct bt_phy` lifecycle/refcount APIs.

### `sources/base-system/bluez/emulator/serial.c`

- Status: `OK`
- Creates PTY-backed HCI command emulator endpoint mapped to a `btdev`, allowing tools to interact with emulated controller through a pseudo-serial device.
- - `open_pty`: allocates PTY (`posix_openpt`), prints slave path, creates `btdev` by selected serial type.

### `sources/base-system/bluez/emulator/serial.h`

- Status: `OK`
- Header for serial-transport emulator endpoint creation and teardown.
- - `enum serial_type`: BREDRLE, BREDR, LE, AMP.

### `sources/base-system/bluez/emulator/server.c`

- Status: `OK`
- Socket server frontend (UNIX and TCP) that accepts emulator clients and binds each connection to a new `btdev` instance; parses H4 packets and returns controller output.
- - `struct server` (type/id/listen fd) and per-connection `struct client` parsing state.

### `sources/base-system/bluez/emulator/server.h`

- Status: `OK`
- Public API for launching and stopping emulator socket servers.
- - `enum server_type`: BREDRLE, BREDR, LE, AMP, MONITOR.

### `sources/base-system/bluez/emulator/smp.c`

- Status: `OK`
- Implements Security Manager Protocol behavior for emulator connections (LE SMP and BR/EDR SMP-over-L2CAP), including legacy and LE Secure Connections pairing paths.
- - Core state: `struct smp`, `struct smp_conn` with randoms, confirm values, keys, ECC material.

### `sources/base-system/bluez/emulator/vhci.c`

- Status: `OK`
- Wrapper around `/dev/vhci` that creates an emulated controller, binds it to `btdev`, and exposes debugfs/devcoredump control helpers.
- - `vhci_open`: sends vendor create request (`HCI_PRIMARY`/`HCI_AMP`), reads assigned index.

### `sources/base-system/bluez/emulator/vhci.h`

- Status: `OK`
- Public interface for VHCI-backed emulated controller object and optional kernel-debug controls.
- - Lifecycle: `vhci_open`, `vhci_close`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
