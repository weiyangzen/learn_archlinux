# Folder Research: sources/base-system/bluez/btio

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/btio/btio.c`

- Status: `OK`
- `btio.c` is BlueZ's GLib-oriented socket helper implementation for Bluetooth transports. It wraps Linux Bluetooth socket setup, option parsing, async connect/accept/listen orchestration, and typed get/set accessors be...
- - `BtIOType` (`BT_IO_L2CAP`, `BT_IO_RFCOMM`, `BT_IO_SCO`, `BT_IO_ISO`) drives protocol-specific behavior.

### `sources/base-system/bluez/btio/btio.h`

- Status: `OK`
- `btio.h` is the public interface for BlueZ BtIO helpers. It defines the option vocabulary, security/mode enums, callback signatures, and API entry points used to create/listen/connect and query/set Bluetooth channels...
- - Error domain:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
