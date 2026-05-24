# Folder Research: sources/base-system/bluez/profiles/network

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/network/bnep.c`

- Status: `OK`
- Implements BlueZ BNEP session plumbing for PAN client/server flows. It wraps kernel BNEP ioctls, negotiates setup messages, manages interface lifecycle (`bnep%d`), and performs bridge attach/detach for server mode.
- - `struct bnep`: per-session state (`GIOChannel`, src/dst roles, destination BDADDR, iface name, connect/disconnect callbacks, setup timeout/watch).

### `sources/base-system/bluez/profiles/network/bnep.h`

- Status: `OK`
- Public header for the network profile BNEP module. Declares session lifecycle, client connect/disconnect callbacks, and server-side attach/delete entry points.
- - Forward declaration: `struct bnep`.

### `sources/base-system/bluez/profiles/network/connection.c`

- Status: `OK`
- Implements device-side PAN peer handling and D-Bus `org.bluez.Network1` interface. Manages outgoing PAN connections, connection state transitions, and property exposure (`Connected`, `Interface`, `UUID`).
- - Constants:

### `sources/base-system/bluez/profiles/network/connection.h`

- Status: `OK`
- Declares the service integration API for network connection handling in the BlueZ network profile.
- - `int connection_register(struct btd_service *service);`

### `sources/base-system/bluez/profiles/network/manager.c`

- Status: `OK`
- Network profile plugin entrypoint. Loads config, initializes BNEP/server subsystems, and registers three BlueZ profiles (`network-panu`, `network-gn`, `network-nap`).
- - `conf_security` (default `TRUE`), populated by `read_config(CONFIGDIR "/network.conf")`.

### `sources/base-system/bluez/profiles/network/network.conf`

- Status: `OK`
- Default configuration template for the network profile plugin.
- - Section: `[General]`.

### `sources/base-system/bluez/profiles/network/server.c`

- Status: `OK`
- Implements adapter-side PAN server functionality and D-Bus `org.bluez.NetworkServer1` API. It listens for inbound BNEP connections, performs authorization/setup, registers SDP records, and manages active server sessio...
- - Constants:

### `sources/base-system/bluez/profiles/network/server.h`

- Status: `OK`
- Declares network server module entry points for initialization and per-adapter role registration.
- - `int server_init(gboolean secure);`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
