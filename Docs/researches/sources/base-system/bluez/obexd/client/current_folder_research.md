# Folder Research: sources/base-system/bluez/obexd/client

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 29
- Recursive files: 29
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/obexd/client/bip-common.c`

- Status: `OK`
- Shared utility layer for BIP client logic: validates BIP-specific argument formats, parses image-properties XML into internal structures, and serializes parsed properties into D-Bus reply payloads.
- - Parsing/validation APIs:

### `sources/base-system/bluez/obexd/client/bip-common.h`

- Status: `OK`
- Public header for reusable BIP parsing/validation helpers and image-properties object processing used by BIP client code.
- - Forward declaration: `struct prop_object`.

### `sources/base-system/bluez/obexd/client/bip.c`

- Status: `OK`
- Implements OBEX BIP-AVRCP client driver and `org.bluez.obex.Image1` D-Bus interface for retrieving image properties, full images, and thumbnails.
- - Driver/interface constants:

### `sources/base-system/bluez/obexd/client/bip.h`

- Status: `OK`
- Minimal module header declaring BIP client lifecycle hooks.
- - `int bip_init(void);`

### `sources/base-system/bluez/obexd/client/bluetooth.c`

- Status: `OK`
- Implements Bluetooth transport backend for OBEX client sessions, including SDP discovery fallback, RFCOMM/L2CAP connect flow, packet MTU probing, and SDP attribute exposure.
- - Transport constants:

### `sources/base-system/bluez/obexd/client/bluetooth.h`

- Status: `OK`
- Declares initialization/teardown entry points for Bluetooth OBEX transport module.
- - `int bluetooth_init(void);`

### `sources/base-system/bluez/obexd/client/driver.c`

- Status: `OK`
- Maintains registry of OBEX client service drivers (`struct obc_driver`) and provides lookup by service name or UUID.
- - Global registry: `static GSList *drivers`.

### `sources/base-system/bluez/obexd/client/driver.h`

- Status: `OK`
- Defines client driver abstraction for service-specific OBEX behavior and registration APIs.
- - `struct obc_driver` fields:

### `sources/base-system/bluez/obexd/client/ftp.c`

- Status: `OK`
- Implements OBEX FTP/PCSuite client driver and `org.bluez.obex.FileTransfer1` per-session D-Bus API for folder navigation and file operations.
- - Driver constants:

### `sources/base-system/bluez/obexd/client/ftp.h`

- Status: `OK`
- Declares FTP module lifecycle hooks.
- - `int ftp_init(void);`

### `sources/base-system/bluez/obexd/client/manager.c`

- Status: `OK`
- Top-level OBEX client manager exposing `org.bluez.obex.Client1` for session creation/removal and orchestrating module initialization.
- - Core interface/path:

### `sources/base-system/bluez/obexd/client/manager.h`

- Status: `OK`
- Declares OBEX client manager lifecycle functions.
- - `int client_manager_init(void);`

### `sources/base-system/bluez/obexd/client/map-event.c`

- Status: `OK`
- Implements in-process registry/dispatch for MAP notification handlers keyed by `(device, mas_id)`.
- - Handler registry: `static GSList *handlers` of `struct mns_handler`.

### `sources/base-system/bluez/obexd/client/map-event.h`

- Status: `OK`
- Defines MAP event schema and callback registration API for notification routing.
- - `enum map_event_type` covering new/deleted/shifted messages, delivery/sending states, and memory status.

### `sources/base-system/bluez/obexd/client/map.c`

- Status: `OK`
- Primary Message Access Profile (MAP) client implementation: registers `org.bluez.obex.MessageAccess1` and dynamic `org.bluez.obex.Message1` objects, handles folder/message listing, message retrieval/push, status updat...
- - Profile/feature constants:

### `sources/base-system/bluez/obexd/client/map.h`

- Status: `OK`
- Declares MAP module lifecycle entry points.
- - `int map_init(void);`

### `sources/base-system/bluez/obexd/client/mns.c`

- Status: `OK`
- Implements Message Notification Server (MNS) OBEX plugin endpoint that receives MAP event reports and dispatches them to registered MAP client handlers.
- - Plugin/session state: `struct mns_session` with event buffer, inbound app params, remote address, MAS instance ID.

### `sources/base-system/bluez/obexd/client/opp.c`

- Status: `OK`
- Implements Object Push Profile client driver and `org.bluez.obex.ObjectPush1` D-Bus API for file send and business-card pull.
- - Interface constants: `OPP_INTERFACE`, `OPP_UUID`, `ERROR_INTERFACE`.

### `sources/base-system/bluez/obexd/client/opp.h`

- Status: `OK`
- Declares OPP module lifecycle functions.
- - `int opp_init(void);`

### `sources/base-system/bluez/obexd/client/pbap.c`

- Status: `OK`
- Implements PBAP client driver and `org.bluez.obex.PhonebookAccess1` interface, including phonebook selection, listing/search/pull operations, PBAP app-parameter filtering, and optional feature/property support from SDP.
- - PBAP constants:

### `sources/base-system/bluez/obexd/client/pbap.h`

- Status: `OK`
- Declares PBAP module lifecycle hooks.
- - `int pbap_init(void);`

### `sources/base-system/bluez/obexd/client/session.c`

- Status: `OK`
- Core OBEX client session engine: connection setup, D-Bus session object exposure, operation queueing, request processing, owner tracking, and graceful shutdown/error propagation.
- - D-Bus interface/path:

### `sources/base-system/bluez/obexd/client/session.h`

- Status: `OK`
- Public API for creating/managing OBEX client sessions and queueing OBEX/transfer operations.
- - Opaque `struct obc_session`.

### `sources/base-system/bluez/obexd/client/sync.c`

- Status: `OK`
- Implements IrMC synchronization client profile exposing `org.bluez.obex.Synchronization1` with phonebook get/put and location selection.
- - Service/target constants:

### `sources/base-system/bluez/obexd/client/sync.h`

- Status: `OK`
- Declares synchronization profile module lifecycle.
- - `int sync_init(void);`

### `sources/base-system/bluez/obexd/client/transfer.c`

- Status: `OK`
- Implements OBEX transfer object lifecycle and `org.bluez.obex.Transfer1` D-Bus interface: file open/staging, GET/PUT execution, progress tracking, suspend/resume/cancel control, and completion callbacks.
- - D-Bus interface: `TRANSFER_INTERFACE` with methods `Suspend`, `Resume`, async `Cancel`.

### `sources/base-system/bluez/obexd/client/transfer.h`

- Status: `OK`
- Declares transfer abstraction APIs used by client profile modules and session engine.
- - Opaque `struct obc_transfer` and callback typedef `transfer_callback_t`.

### `sources/base-system/bluez/obexd/client/transport.c`

- Status: `OK`
- Simple registry for OBEX client transports (`struct obc_transport`) with lookup by name.
- - Global list: `static GSList *transports`.

### `sources/base-system/bluez/obexd/client/transport.h`

- Status: `OK`
- Defines transport abstraction interface for OBEX client connection backends.
- - Callback type: `obc_transport_func(GIOChannel *io, GError *err, gpointer user_data)`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
