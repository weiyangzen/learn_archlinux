# Folder Research: sources/base-system/bluez/profiles/iap

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/iap/main.c`

- Status: `OK`
- `main.c` is a small BlueZ profile helper daemon that registers an `org.bluez.Profile1` endpoint for an iAP-like RFCOMM service on the system D-Bus. It exposes `/org/bluez/iap`, registers profile metadata through `org....
- - `IAP_PATH` (`/org/bluez/iap`): exported object path implementing `org.bluez.Profile1`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
