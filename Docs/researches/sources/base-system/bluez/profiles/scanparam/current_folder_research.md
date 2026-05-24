# Folder Research: sources/base-system/bluez/profiles/scanparam

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/scanparam/scan.c`

- Status: `OK`
- Implements the BlueZ Scan Parameters Client profile plugin on the daemon side. It discovers Scan Parameters Service characteristics on a remote LE device, writes scan interval/window defaults, and subscribes to Scan R...
- - `struct scan`: per-service runtime state (`btd_device`, `gatt_db`, `bt_gatt_client`, discovered service attribute, interval/window handle, notification callback id).

### `sources/base-system/bluez/profiles/scanparam/scpp.c`

- Status: `OK`
- Implements a reusable Scan Parameters Client Profile (SCPP) helper object for legacy/attribute-based BlueZ code paths. It manages discovery, CCC setup, refresh notifications, and writing scan interval/window values.
- - `struct bt_scpp` fields:

### `sources/base-system/bluez/profiles/scanparam/scpp.h`

- Status: `OK`
- Declares the public interface for the SCPP helper object implemented in `scpp.c`.
- - Opaque type: `struct bt_scpp;`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
