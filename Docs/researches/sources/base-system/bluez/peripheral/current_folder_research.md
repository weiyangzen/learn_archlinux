# Folder Research: sources/base-system/bluez/peripheral

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/peripheral/attach.c`

- Status: `OK`
- - Purpose: BR/EDR UART attachment helper that configures a serial TTY as an HCI UART transport and keeps one global attachment FD alive across runtime.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/attach.h`

- Status: `OK`
- - Purpose: Public interface for UART HCI attach lifecycle.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/efivars.c`

- Status: `OK`
- - Purpose: Read/write helper for persistent EFI variables under `efivarfs`, used to store Bluetooth static address.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/efivars.h`

- Status: `OK`
- - Purpose: EFI variable flags and read/write API contract for peripheral init code.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/gap.c`

- Status: `OK`
- - Purpose: BlueZ management-plane orchestrator for LE peripheral mode: controller selection, settings, naming, security key reset, GATT startup, and advertising enablement.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/gap.h`

- Status: `OK`
- - Purpose: Public control surface for GAP/management orchestration module.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/gatt.c`

- Status: `OK`
- - Purpose: LE ATT/GATT server endpoint that accepts L2CAP ATT connections, hosts local services, and builds a peer GATT client for discovery/service-changed handling.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/gatt.h`

- Status: `OK`
- - Purpose: Public interface for GATT server identity injection and lifecycle.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/log.c`

- Status: `OK`
- - Purpose: Minimal kernel log endpoint lifecycle (`/dev/kmsg`) for peripheral process startup/shutdown.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/log.h`

- Status: `OK`
- - Purpose: Header exposing kernel-log FD lifecycle helpers.
- - Important symbols/config:

### `sources/base-system/bluez/peripheral/main.c`

- Status: `OK`
- - Purpose: Process entrypoint coordinating init-specific filesystem prep, persistent BLE address handling, shell supervision, Bluetooth management startup, and clean shutdown.
- - Important symbols/config:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
