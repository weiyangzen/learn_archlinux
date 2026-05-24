# Folder Research: sources/base-system/bluez/profiles/ranging

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/profiles/ranging/rap.c`

- Status: `OK`
- `rap.c` is the BlueZ profile/plugin integration layer for RAP (Ranging Profile). It binds RAP lifecycle to BlueZ device/service hooks, creates RAP instances per device, and coordinates shared adapter-level HCI access...
- - `struct rap_adapter_data`: adapter-scoped shared resources (`struct bt_hci *hci`, `ref_count`), enabling one raw HCI channel per adapter.

### `sources/base-system/bluez/profiles/ranging/rap_hci.c`

- Status: `OK`
- `rap_hci.c` implements RAP’s LE Channel Sounding (CS) HCI integration: per-device CS state machine management, LE CS subevent registrations, command/event sequencing, and parsing of CS procedure result payloads into R...
- - `enum cs_state` + `state_names[]`: CS control states (`INIT`, `WAIT_CONFIG_CMPLT`, `WAIT_SEC_CMPLT`, `WAIT_PROC_CMPLT`, `STARTED`, etc.).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
