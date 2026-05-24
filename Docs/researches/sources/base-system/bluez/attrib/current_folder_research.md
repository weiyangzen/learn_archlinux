# Folder Research: sources/base-system/bluez/attrib

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 11
- Recursive files: 11
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/attrib/att-database.h`

- Status: `OK`
- Defines the in-memory attribute record shape and simple access-control requirement flags used by legacy BlueZ ATT/GATT database code.
- - `enum { ATT_NONE, ATT_AUTHENTICATION, ATT_AUTHORIZATION, ATT_NOT_PERMITTED }`: coarse read/write policy markers.

### `sources/base-system/bluez/attrib/att.c`

- Status: `OK`
- Implements ATT protocol marshalling/unmarshalling: error-string mapping, data list allocation, and full request/response PDU encode/decode routines.
- - Helpers:

### `sources/base-system/bluez/attrib/att.h`

- Status: `OK`
- Declares ATT protocol constants and PDU encode/decode helpers for virtually all core ATT procedures.
- - Opcode constants: `ATT_OP_*` (MTU exchange, read/write variants, notifications/indications, signed write).

### `sources/base-system/bluez/attrib/gatt.c`

- Status: `OK`
- Implements asynchronous higher-level GATT procedures on top of ATT PDU helpers and `GAttrib` transport: discovery, reads (including long reads), writes (including long/reliable writes), descriptor operations, and SDP...
- - Stateful operation structs with ref/lifetime handling:

### `sources/base-system/bluez/attrib/gatt.h`

- Status: `OK`
- Declares high-level asynchronous GATT client operations and related data structures for discovered services, characteristics, included services, and descriptors.
- - Characteristic property flags: `GATT_CHR_PROP_*`.

### `sources/base-system/bluez/attrib/gattrib.c`

- Status: `OK`
- Implements `GAttrib` object lifecycle, ATT request dispatch/re-dispatch, callback registration, notification forwarding, and MTU buffer management.
- - `struct _GAttrib`: owns `bt_att`, optional cloned `bt_gatt_client`, GLib IO channel, callback queues, reusable MTU buffer, and tracked request IDs.

### `sources/base-system/bluez/attrib/gattrib.h`

- Status: `OK`
- Declares `GAttrib`, a compatibility wrapper around BlueZ shared `bt_att`/`bt_gatt_client` APIs with GLib-style callbacks and request/notification registration helpers.
- - Constants:

### `sources/base-system/bluez/attrib/gatttool.c`

- Status: `OK`
- Implements the non-interactive `gatttool` CLI: argument parsing, connection bootstrap, operation dispatch (discover/read/write/descriptor/listen), and result printing.
- - Global option state: adapter/device, addr type, security level, handle range, UUID, MTU/PSM, command flags.

### `sources/base-system/bluez/attrib/gatttool.h`

- Status: `OK`
- Declares small shared utility entry points used by `gatttool.c` and interactive mode implementation.
- - `interactive(...)`: interactive REPL entry point.

### `sources/base-system/bluez/attrib/interactive.c`

- Status: `OK`
- Implements `gatttool` interactive REPL mode with readline integration, command parsing/completion, connection lifecycle control, and async GATT operations.
- - Global session state: `iochannel`, `attrib`, `event_loop`, prompt buffer, destination/security/transport options.

### `sources/base-system/bluez/attrib/utils.c`

- Status: `OK`
- Houses shared utilities for `gatttool`: transport connection setup (`gatt_connect`) and hex-string-to-bytes conversion (`gatt_attr_data_from_string`).
- - `gatt_connect(...)`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
