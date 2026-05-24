# Folder Research: sources/base-system/bluez/client/btpclient

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/client/btpclient/bap.c`

- Status: `OK`
- Implements the BTP BAP (Basic Audio Profile test service) bridge for `btpclient`. It exposes minimal BAP commands over the BTP socket and maps them to existing BlueZ D-Bus state.
- - `static struct btp *btp`: service-global handle used for BTP send/register operations.

### `sources/base-system/bluez/client/btpclient/bap.h`

- Status: `OK`
- Public interface for BAP service registration in the BTP client subsystem.
- - `bool bap_register_service(struct btp *btp_, struct l_dbus *dbus_, struct l_dbus_client *client);`

### `sources/base-system/bluez/client/btpclient/btpclient.c`

- Status: `OK`
- Main BTP client daemon entrypoint. Connects to BlueZ over system D-Bus, mirrors adapter/device/GATT topology into local structures, and exposes BTP services over a Unix socket transport.
- - Global state:

### `sources/base-system/bluez/client/btpclient/btpclient.h`

- Status: `OK`
- Shared internal header defining core in-memory model structs (`adapter`, `device`, `agent`, `gatt_attribute`) and cross-module helper APIs.
- - Structs:

### `sources/base-system/bluez/client/btpclient/btpclientctl.c`

- Status: `OK`
- Interactive/non-interactive CLI controller for BTP testing. It acts as a Unix socket server, accepts one `btpclient` peer, sends BTP commands, and decodes/prints responses/events.
- - Core runtime structs:

### `sources/base-system/bluez/client/btpclient/core.c`

- Status: `OK`
- Implements BTP CORE service command handlers and service lifecycle orchestration for dynamic registration/unregistration of GAP/GATT/BAP services.
- - `static struct btp *btp`, `static struct l_dbus *dbus`: CORE-level context.

### `sources/base-system/bluez/client/btpclient/core.h`

- Status: `OK`
- Declares CORE service registration entry used by daemon startup.
- - `void core_register_service(struct btp *btp, struct l_dbus *dbus, struct l_dbus_client *client);`

### `sources/base-system/bluez/client/btpclient/gap.c`

- Status: `OK`
- Implements the full BTP GAP service bridge over BlueZ D-Bus: adapter settings, discovery, advertising, connect/disconnect, pairing agent flows, and GAP events.
- - Constants/interfaces:

### `sources/base-system/bluez/client/btpclient/gap.h`

- Status: `OK`
- Public GAP service interface and D-Bus proxy callback hooks used by the btpclient core.
- - Lifecycle:

### `sources/base-system/bluez/client/btpclient/gatt.c`

- Status: `OK`
- Implements BTP GATT service commands on top of cached BlueZ GATT proxy objects: discovery by UUID, descriptor listing, read/read-by-UUID, write/write-without-response.
- - `static struct btp *btp`, `static bool gatt_service_registered`.

### `sources/base-system/bluez/client/btpclient/gatt.h`

- Status: `OK`
- Declares GATT BTP service lifecycle API.
- - `gatt_register_service(struct btp *btp_, struct l_dbus *dbus_, struct l_dbus_client *client)`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
