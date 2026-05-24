# Folder Research: sources/base-system/bluez/client

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 25
- Recursive files: 54
- Direct child folders: 2

## Direct Child Folders

- `sources/base-system/bluez/client/btpclient`
- `sources/base-system/bluez/client/scripts`

## Direct File Signals

### `sources/base-system/bluez/client/admin.c`

- Status: `OK`
- Implements the `admin` bt-shell submenu for BlueZ admin policy control. It discovers admin-policy DBus interfaces and exposes a single `allow` command to read or set service allowlists.
- - `AdminPolicySet1` and `AdminPolicyStatus1` interfaces are discovered via `GDBusClient` on `/org/bluez`.

### `sources/base-system/bluez/client/admin.h`

- Status: `OK`
- Declares lifecycle hooks for the admin submenu.
- - `void admin_add_submenu(void);`

### `sources/base-system/bluez/client/adv_monitor.c`

- Status: `OK`
- Implements local advertisement-monitor application support for bt-shell. It can register monitor objects over DBus, manage monitor patterns/RSSI criteria, and print supported manager capabilities.
- - Paths/interfaces:

### `sources/base-system/bluez/client/adv_monitor.h`

- Status: `OK`
- Declares command-side APIs for advertisement monitor manager/app/monitor operations.
- - Manager lifecycle: `adv_monitor_add_manager`, `adv_monitor_remove_manager`.

### `sources/base-system/bluez/client/advertising.c`

- Status: `OK`
- Provides bt-shell LE advertising object management, exposing `org.bluez.LEAdvertisement1` and runtime mutators for service UUIDs, solicit UUIDs, service/manufacturer/data payloads, discoverability, interval, local nam...
- - Object path/interface: `AD_PATH` (`/org/bluez/advertising`), `AD_IFACE`.

### `sources/base-system/bluez/client/advertising.h`

- Status: `OK`
- Declares bt-shell advertising registration and all ad/srd mutator APIs.
- - Data lanes/constants:

### `sources/base-system/bluez/client/agent.c`

- Status: `OK`
- Implements an `org.bluez.Agent1` object for pairing/authorization workflows in bt-shell, including interactive and auto-approval modes.
- - Constants:

### `sources/base-system/bluez/client/agent.h`

- Status: `OK`
- Declares public agent-control functions and completion status check.
- - `agent_register`, `agent_unregister`, `agent_default`.

### `sources/base-system/bluez/client/assistant.c`

- Status: `OK`
- Implements `assistant` submenu around `org.bluez.MediaAssistant1` objects, enabling listing/showing assistants and pushing metadata/device/Broadcast Code QoS information.
- - Interface constant: `MEDIA_ASSISTANT_INTERFACE`.

### `sources/base-system/bluez/client/assistant.h`

- Status: `OK`
- Declares submenu lifecycle hooks for media assistant commands.
- - `assistant_add_submenu()`

### `sources/base-system/bluez/client/display.c`

- Status: `OK`
- Provides readline-safe printing, hex dump formatting, and temporary prompt override/release helpers for interactive shell flows.
- - Output helpers:

### `sources/base-system/bluez/client/display.h`

- Status: `OK`
- Declares console color macros and prompt/print utilities used by bt-shell components.
- - ANSI color macros: `COLOR_OFF`, `COLOR_RED`, `COLOR_GREEN`, etc.

### `sources/base-system/bluez/client/gatt.c`

- Status: `OK`
- Large bt-shell GATT module handling both remote attribute operations (read/write/notify/acquire) and local GATT database emulation/registration (services, characteristics, descriptors, includes, profile/app registrati...
- - Interfaces/constants:

### `sources/base-system/bluez/client/gatt.h`

- Status: `OK`
- Declares the public API for bt-shell GATT management across remote operations, local attribute operations, and application/local-DB registration helpers.
- - Remote object lifecycle hooks:

### `sources/base-system/bluez/client/hci.c`

- Status: `OK`
- Implements `hci` submenu for low-level HCI channel operations: open/close channel, send commands/data, and register event callbacks.
- - Global state: `struct bt_hci *hci`, event registry queue `events`.

### `sources/base-system/bluez/client/hci.h`

- Status: `OK`
- Declares lifecycle hooks for HCI submenu registration.
- - `hci_add_submenu()`

### `sources/base-system/bluez/client/main.c`

- Status: `OK`
- `main.c` is the primary `bluetoothctl` client entrypoint for BlueZ’s D-Bus-driven interactive shell. It wires controller/device discovery, per-device operations, advertising, GATT interaction, bearer handling (LE/BRED...
- - Global state:

### `sources/base-system/bluez/client/mgmt.c`

- Status: `OK`
- `mgmt.c` implements the BlueZ Management (`mgmt`) CLI submenu and monitor submenu. It talks to the kernel Bluetooth management socket through `src/shared/mgmt` APIs, exposing controller config, discovery, pairing, key...
- - Global control state:

### `sources/base-system/bluez/client/mgmt.h`

- Status: `OK`
- `mgmt.h` is the minimal public header exposing the management submenu lifecycle and index selection APIs to other client compilation units (primarily `main.c`).
- - `void mgmt_add_submenu(void);`

### `sources/base-system/bluez/client/player.c`

- Status: `OK`
- Large BlueZ `bluetoothctl` client module implementing three submenus: `player`, `endpoint`, and `transport`. It acts as an interactive test/control surface for AVRCP media control, MediaEndpoint registration/configura...
- - Global state and caches:

### `sources/base-system/bluez/client/player.h`

- Status: `OK`
- Minimal public header exposing submenu lifecycle entry points for the player module.
- - `void player_add_submenu(void);`

### `sources/base-system/bluez/client/print.c`

- Status: `OK`
- Shared formatting/inspection helpers for BlueZ client D-Bus properties and iterators. Centralizes readable output for primitive, variant, array, dict-entry, and UUID values.
- - Core functions:

### `sources/base-system/bluez/client/print.h`

- Status: `OK`
- Public declaration header for shared D-Bus/property print helpers used by BlueZ client submodules.
- - `print_property(GDBusProxy *proxy, const char *name)`

### `sources/base-system/bluez/client/telephony.c`

- Status: `OK`
- BlueZ client submenu implementing telephony control over `org.bluez.Telephony1` and `org.bluez.Call1`: listing/selecting audio gateways, dialing/hangup-all, and call operations (list/show/answer/hangup).
- - Interface constants:

### `sources/base-system/bluez/client/telephony.h`

- Status: `OK`
- Public header exposing telephony submenu lifecycle hooks for bluetoothctl client integration.
- - `void telephony_add_submenu(void);`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
