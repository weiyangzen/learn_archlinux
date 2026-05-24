# Folder Research: sources/base-system/bluez/obexd/src

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 26
- Recursive files: 26
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/obexd/src/genbuiltin`

- Status: `OK`
- Shell helper that generates C declarations/array entries for built-in OBEX plugins from positional arguments.
- - Emits `extern const struct obex_plugin_desc __obex_builtin_<name>;` per plugin argument.

### `sources/base-system/bluez/obexd/src/log.c`

- Status: `OK`
- Implements logging and debug-selector initialization for `obexd` using syslog and linker-section based debug descriptors.
- - `info()`, `error()`, `obex_debug()` map to `vsyslog` levels INFO/ERR/DEBUG.

### `sources/base-system/bluez/obexd/src/log.h`

- Status: `OK`
- Declares logging APIs and defines the `DBG` macro infrastructure that registers per-callsite debug descriptors.
- - Public log APIs: `info`, `error`, `obex_debug`, init/cleanup/enable functions.

### `sources/base-system/bluez/obexd/src/logind.c`

- Status: `OK`
- SYSTEMD-only session-activity gate: enables/disables OBEX functionality based on whether the user is active.
- - Compiled under `#ifdef SYSTEMD`.

### `sources/base-system/bluez/obexd/src/logind.h`

- Status: `OK`
- Header-level abstraction for logind activity gating with SYSTEMD and non-SYSTEMD implementations.
- - Callback typedefs: `logind_init_cb`, `logind_exit_cb`.

### `sources/base-system/bluez/obexd/src/main.c`

- Status: `OK`
- Daemon entrypoint: parses CLI options, initializes logging/DBus/plugins/server/client manager, and drives GLib main loop.
- - Signal handling via `signalfd` for `SIGINT`, `SIGTERM`, `SIGUSR2`.

### `sources/base-system/bluez/obexd/src/manager.c`

- Status: `OK`
- Implements OBEX D-Bus management surface: agent registration/authorization, session and transfer object exposure, and transfer state signaling.
- - D-Bus paths/interfaces rooted at `/org/bluez/obex`.

### `sources/base-system/bluez/obexd/src/manager.h`

- Status: `OK`
- Public API for manager/D-Bus layer used by protocol and daemon lifecycle code.
- - Defines service name `OBEXD_SERVICE` (`org.bluez.obex`).

### `sources/base-system/bluez/obexd/src/map_ap.h`

- Status: `OK`
- Defines Message Access Profile (MAP) application-parameter tag constants.
- - `enum map_ap_tag` values 0x01..0x19.

### `sources/base-system/bluez/obexd/src/mimetype.c`

- Status: `OK`
- Maintains MIME-type driver registry and asynchronous object I/O watch callbacks.
- - Driver list: `obex_mime_type_driver_register/unregister/find`.

### `sources/base-system/bluez/obexd/src/mimetype.h`

- Status: `OK`
- Declares MIME-type driver interface and object I/O watch callback contract.
- - `struct obex_mime_type_driver` operations: `open/close/read/write/flush/get_next_header/copy/move/remove`.

### `sources/base-system/bluez/obexd/src/obex-priv.h`

- Status: `OK`
- Private OBEX session structure shared across internal source files.
- - `struct obex_session` stores transport channel, protocol metadata, transfer state, service pointers, and driver/object state.

### `sources/base-system/bluez/obexd/src/obex.c`

- Status: `OK`
- Core OBEX protocol engine: parses headers, dispatches OBEX operations, manages object transfer streams, and coordinates service/mimetype drivers.
- - Command handlers: `cmd_connect`, `cmd_disconnect`, `cmd_put`, `cmd_get`, `cmd_setpath`, `cmd_action`, `cmd_abort`.

### `sources/base-system/bluez/obexd/src/obex.conf`

- Status: `OK`
- D-Bus policy configuration granting ownership and messaging rights for `org.bluez.obex`.
- - Root policy allows owning/sending to `org.bluez.obex` plus key interfaces (`Agent1`, `Client1`, `Session1`, `Transfer1`, `ObjectPush1`, `PhonebookAccess1`, `Synchronization1`, `MessageAccess1`, `Message1`).

### `sources/base-system/bluez/obexd/src/obex.h`

- Status: `OK`
- Public protocol utility header for session-level operations and constants.
- - Sentinels: `OBJECT_SIZE_UNKNOWN (-1)`, `OBJECT_SIZE_DELETE (-2)`, `TARGET_SIZE (16)`.

### `sources/base-system/bluez/obexd/src/obex.service.in`

- Status: `OK`
- Systemd unit template for launching OBEX daemon as a D-Bus-activated service.
- - `Type=dbus`, `BusName=org.bluez.obex`.

### `sources/base-system/bluez/obexd/src/obexd.h`

- Status: `OK`
- Common daemon-wide declarations for plugin control, manager lifecycle, runtime options, and OBEX profile bit flags.
- - Service bit flags: `OBEX_OPP`, `OBEX_FTP`, `OBEX_BIP`, `OBEX_PBAP`, `OBEX_IRMC`, `OBEX_PCSUITE`, `OBEX_SYNCEVOLUTION`, `OBEX_MAS`, `OBEX_MNS`.

### `sources/base-system/bluez/obexd/src/org.bluez.obex.service.in`

- Status: `OK`
- D-Bus service activation file template for `org.bluez.obex`.
- - `[D-BUS Service]` section with `Name=org.bluez.obex`.

### `sources/base-system/bluez/obexd/src/plugin.c`

- Status: `OK`
- Loads, filters, initializes, and unloads OBEX plugins (built-in and optional external shared objects).
- - Internal `struct obex_plugin { handle, desc }` list.

### `sources/base-system/bluez/obexd/src/plugin.h`

- Status: `OK`
- Defines plugin descriptor ABI and macro for declaring built-in or external plugin descriptors.
- - `struct obex_plugin_desc { name, init, exit }`.

### `sources/base-system/bluez/obexd/src/server.c`

- Status: `OK`
- Creates and manages OBEX server instances by combining registered service drivers with transport drivers.
- - Global server list `servers`.

### `sources/base-system/bluez/obexd/src/server.h`

- Status: `OK`
- Declares server instance structure and lifecycle APIs.
- - `struct obex_server` fields: selected transport driver, transport private data, attached service drivers list.

### `sources/base-system/bluez/obexd/src/service.c`

- Status: `OK`
- Maintains registry of OBEX service drivers and provides lookup/list utilities by service bitmask and target/who identifiers.
- - Global registry `drivers`.

### `sources/base-system/bluez/obexd/src/service.h`

- Status: `OK`
- Declares OBEX service driver ABI used by plugins/services.
- - `struct obex_service_driver` fields:

### `sources/base-system/bluez/obexd/src/transport.c`

- Status: `OK`
- Registers and enumerates transport drivers (Bluetooth, TCP, etc.) for OBEX server startup.
- - Global list `drivers`.

### `sources/base-system/bluez/obexd/src/transport.h`

- Status: `OK`
- Declares transport driver interface used by server/session layers.
- - `struct obex_transport_driver` fields:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
