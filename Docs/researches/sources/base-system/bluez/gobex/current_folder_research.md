# Folder Research: sources/base-system/bluez/gobex

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 12
- Recursive files: 12
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/gobex/gobex-apparam.c`

- Status: `OK`
- Implements OBEX application-parameters (TLV-like) container handling: decode from raw bytes, encode to bytes, set/get typed tag values, and lifecycle management.
- - `struct _GObexApparam`: wraps a `GHashTable *tags` keyed by tag ID.

### `sources/base-system/bluez/gobex/gobex-apparam.h`

- Status: `OK`
- Public API declaration for OBEX application-parameter container (`GObexApparam`) and typed read/write helpers.
- - Opaque type: `typedef struct _GObexApparam GObexApparam;`

### `sources/base-system/bluez/gobex/gobex-debug.h`

- Status: `OK`
- Defines debug categories and lightweight logging/hex-dump helpers for the gobex subsystem.
- - Debug mask bits:

### `sources/base-system/bluez/gobex/gobex-defs.c`

- Status: `OK`
- Implements the GLib error-domain function for gobex.
- - `g_obex_error_quark()` returns `g_quark_from_static_string("g-obex-error-quark")`.

### `sources/base-system/bluez/gobex/gobex-defs.h`

- Status: `OK`
- Defines shared enums/types for gobex data ownership, error handling, and streaming callbacks.
- - Data policy enum:

### `sources/base-system/bluez/gobex/gobex-header.c`

- Status: `OK`
- Implements OBEX header object model and codec: typed header creation, decode/encode, conversion helpers (Unicode/bytes/integers), and varargs header-list construction.
- - Internal encoding classes inferred from ID high bits:

### `sources/base-system/bluez/gobex/gobex-header.h`

- Status: `OK`
- Declares OBEX header constants and the public typed header API.
- - Header ID constants (examples):

### `sources/base-system/bluez/gobex/gobex-packet.c`

- Status: `OK`
- Implements OBEX packet container, including opcode/final-bit handling, header list management, optional non-header data region, packet encode/decode, and streaming body callback insertion.
- - `struct _GObexPacket` fields:

### `sources/base-system/bluez/gobex/gobex-packet.h`

- Status: `OK`
- Declares OBEX operation/response code constants and packet API for building/parsing protocol messages.
- - Request opcode constants:

### `sources/base-system/bluez/gobex/gobex-transfer.c`

- Status: `OK`
- Implements high-level OBEX transfer state machine for PUT/GET client and server flows, including chunk callbacks, SRM-aware pacing, abort/cancel behavior, and completion dispatch.
- - Global transfer registry:

### `sources/base-system/bluez/gobex/gobex.c`

- Status: `OK`
- Core gobex engine: transport I/O loop, request queueing, pending-request tracking, request/response dispatch, SRM/SRMP negotiation, connection/authentication handling, and high-level OBEX operations.
- - Global debug state:

### `sources/base-system/bluez/gobex/gobex.h`

- Status: `OK`
- Public top-level gobex API: object lifecycle, request/response primitives, request-handler hooks, suspend/resume controls, high-level client operations, and transfer helpers.
- - Transport enum:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
