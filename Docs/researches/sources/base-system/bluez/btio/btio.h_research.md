# Research: sources/base-system/bluez/btio/btio.h

## Purpose
`btio.h` is the public interface for BlueZ BtIO helpers. It defines the option vocabulary, security/mode enums, callback signatures, and API entry points used to create/listen/connect and query/set Bluetooth channels via GLib `GIOChannel`.

## Important Symbols and Configuration
- Error domain:
- `BT_IO_ERROR` macro and `bt_io_error_quark()`.
- Option enum `BtIOOption`:
- Endpoint addressing (`SOURCE`, `DEST`, `*_BDADDR`, `*_TYPE`).
- Channel selectors (`CHANNEL`, `PSM`, `CID`, source/dest channel variants).
- Security/tuning (`SEC_LEVEL`, `KEY_SIZE`, `MTU`, `IMTU`, `OMTU`, `MODE`, `FLUSHABLE`, `PRIORITY`, `PHY`, `VOICE`).
- Connection metadata (`HANDLE`, `CLASS`, `CENTRAL`, `DEFER_TIMEOUT`).
- ISO-specific (`QOS`, `BASE`, `ISO_BC_SID`, `ISO_BC_NUM_BIS`, `ISO_BC_BIS`).
- Security enum `BtIOSecLevel`: SDP/LOW/MEDIUM/HIGH.
- Mode enum `BtIOMode`: BASIC/ERTM/STREAMING/LE_FLOWCTL/EXT_FLOWCTL/ISO.
- Callback typedefs:
- `BtIOConfirm(GIOChannel*, gpointer)` for deferred inbound confirmation.
- `BtIOConnect(GIOChannel*, GError*, gpointer)` for async completion notifications.

## Dependencies
- Requires GLib (`glib.h`) and types from Linux Bluetooth headers indirectly through option payload usage in callers (for example ISO QoS/base structs passed through varargs).
- API design depends on C varargs and sentinel termination (`BT_IO_OPT_INVALID`).

## Integration Role
- Acts as the stable contract between BlueZ BtIO implementation (`btio.c`) and consumers.
- Encodes protocol-agnostic connection configuration into a single enum-driven varargs API.
- Enables higher-level modules to avoid direct socket-level branching by protocol.

## Risks and Edge Cases
- Varargs API is type-unsafe at compile time; misuse can corrupt behavior silently.
- Option compatibility is protocol-specific; header does not enforce which options are valid for L2CAP vs RFCOMM vs SCO vs ISO.
- ISO-related options depend on newer kernel/userland definitions; portability may vary.

## Study Notes
- Always terminate option lists with `BT_IO_OPT_INVALID`.
- Read this header together with `btio.c` option parsing to know per-option expectations and per-transport validity.
- `bt_io_bcast_accept` is specialized; only a narrow subset of options is meaningful there.
