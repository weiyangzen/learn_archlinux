# Folder Research: sources/base-system/bluez/profiles/deviceinfo

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/deviceinfo/deviceinfo.c`

- Status: `OK`
- This file implements the BlueZ `deviceinfo` plugin profile for LE Device Information Service (DIS, UUID `0x180A`). Its active function is to locate the PNP ID characteristic and read it when the service is accepted, t...
- - `PNP_ID_SIZE` (`7`): minimum payload length for PNP ID.

### `sources/base-system/bluez/profiles/deviceinfo/dis.c`

- Status: `OK`
- This file provides a reusable Device Information Service client object (`struct bt_dis`) for reading the PNP ID characteristic, handling discovery when needed, and exposing parsed values through a notification callback.
- - `DIS_UUID16` (`0x180a`): DIS service UUID.

### `sources/base-system/bluez/profiles/deviceinfo/dis.h`

- Status: `OK`
- This header defines the public API for the `bt_dis` Device Information Service helper object used to read and report PNP ID information.
- - Opaque type: `struct bt_dis;`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
