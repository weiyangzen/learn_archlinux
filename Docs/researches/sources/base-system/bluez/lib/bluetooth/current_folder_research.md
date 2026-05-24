# Folder Research: sources/base-system/bluez/lib/bluetooth

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 18
- Recursive files: 18
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/lib/bluetooth/bluetooth.c`

- Status: `OK`
- Implements core BlueZ utility functions shared across the userspace Bluetooth stack: BDADDR conversion helpers, formatted printing wrappers, allocator wrappers, HCI error-to-`errno` mapping, and Bluetooth company ID t...
- - Address helpers: `baswap`, `batostr`, `strtoba`, `ba2str`, `ba2strlc`, `str2ba`, `ba2oui`, `bachk`.

### `sources/base-system/bluez/lib/bluetooth/bluetooth.h`

- Status: `OK`
- Defines foundational Bluetooth userspace constants, socket options, types, endian/unaligned helpers, and public utility function prototypes used by BlueZ libraries and applications.
- - Protocol and socket levels: `BTPROTO_*`, `SOL_*`, `SOL_BLUETOOTH`.

### `sources/base-system/bluez/lib/bluetooth/bnep.h`

- Status: `OK`
- Declares Bluetooth Network Encapsulation Protocol (BNEP) constants, wire structs, and ioctl request structures for PAN (Personal Area Networking) support over Bluetooth.
- - UUID and service constants: `BNEP_BASE_UUID`, `BNEP_SVC_PANU`, `BNEP_SVC_NAP`, `BNEP_SVC_GN`.

### `sources/base-system/bluez/lib/bluetooth/cmtp.h`

- Status: `OK`
- Defines CMTP (CAPI Message Transport Protocol) defaults and ioctl-facing structures for Bluetooth CAPI-over-RFCOMM style transport management.
- - MTU defaults: `CMTP_MINIMUM_MTU`, `CMTP_DEFAULT_MTU`.

### `sources/base-system/bluez/lib/bluetooth/hci.c`

- Status: `OK`
- Implements BlueZ userspace HCI helper library logic: string/bitfield translation utilities, controller discovery/routing, raw HCI socket request transport, and many high-level wrappers around specific HCI commands/eve...
- - Internal mapping type: `hci_map` and converters:

### `sources/base-system/bluez/lib/bluetooth/hci.h`

- Status: `OK`
- Primary HCI userspace ABI header for BlueZ: defines HCI constants, opcodes, packet/event formats, ioctl contracts, socket address/filter structures, and command/event payload structs for BR/EDR, AMP, and LE control pa...
- - Device/system constants: `HCI_MAX_DEV`, frame/event size limits, bus types (`HCI_USB`, `HCI_UART`, etc.), controller types (`HCI_PRIMARY`, `HCI_AMP`), device flags enum.

### `sources/base-system/bluez/lib/bluetooth/hci_lib.h`

- Status: `OK`
- Public helper API for BlueZ HCI user-space control. It exposes convenience wrappers for opening HCI devices, sending commands/requests, querying controller/remote properties, and string/bitmask conversion helpers.
- - Core structs: `struct hci_request`, `struct hci_version`.

### `sources/base-system/bluez/lib/bluetooth/hidp.h`

- Status: `OK`
- Header for HIDP (Human Interface Device Protocol) userspace control via ioctls and connection metadata structures.
- - MTU defaults: `HIDP_MINIMUM_MTU`, `HIDP_DEFAULT_MTU`.

### `sources/base-system/bluez/lib/bluetooth/iso.h`

- Status: `OK`
- Defines Bluetooth ISO socket address structures and basic defaults for isochronous transport usage.
- - Defaults: `ISO_DEFAULT_MTU`, `ISO_MAX_NUM_BIS`.

### `sources/base-system/bluez/lib/bluetooth/l2cap.h`

- Status: `OK`
- Defines L2CAP socket ABI, option flags, protocol command constants, feature bits, and wire-level packed structures.
- - Socket defaults/options: `L2CAP_DEFAULT_MTU`, `L2CAP_OPTIONS`, `struct l2cap_options`, `L2CAP_LM_*` flags.

### `sources/base-system/bluez/lib/bluetooth/mgmt.h`

- Status: `OK`
- Comprehensive ABI header for BlueZ management channel (kernel controller management opcodes, events, statuses, and payload structs).
- - Core framing: `struct mgmt_hdr`, `MGMT_HDR_SIZE`, `struct mgmt_tlv`, `struct mgmt_addr_info`.

### `sources/base-system/bluez/lib/bluetooth/rfcomm.h`

- Status: `OK`
- RFCOMM userspace ABI definitions for socket addressing, link-mode options, and RFCOMM TTY device ioctls.
- - Defaults/constants: `RFCOMM_DEFAULT_MTU`, `RFCOMM_PSM`.

### `sources/base-system/bluez/lib/bluetooth/sco.h`

- Status: `OK`
- Defines SCO socket address and option ABI used for synchronous audio links.
- - Defaults/timeouts: `SCO_DEFAULT_MTU`, `SCO_DEFAULT_FLUSH_TO`, `SCO_CONN_TIMEOUT`, `SCO_DISCONN_TIMEOUT`, `SCO_CONN_IDLE_TIMEOUT`.

### `sources/base-system/bluez/lib/bluetooth/sdp.c`

- Status: `OK`
- Main BlueZ SDP implementation: record/data model management, PDU encode/decode, synchronous and asynchronous SDP transactions, and session connection logic (local Unix socket and remote L2CAP).
- - Core constants: `SDP_MAX_ATTR_LEN`, `SDP_LARGE_L2CAP_MTU`, request/response limits from `sdp.h`.

### `sources/base-system/bluez/lib/bluetooth/sdp.h`

- Status: `OK`
- Defines core SDP protocol constants, UUID/service class identifiers, attribute IDs, PDU IDs/errors, and primary data structures (`uuid_t`, `sdp_record_t`, `sdp_data_t`).
- - Transport/config constants: `SDP_UNIX_PATH`, response timeout, request/response buffer sizes, `SDP_PSM`.

### `sources/base-system/bluez/lib/bluetooth/sdp_lib.h`

- Status: `OK`
- Public API declaration header for BlueZ SDP library: list helpers, session handling, sync/async queries, record construction/update, UUID utilities, and parse/generate helpers.
- - Generic list API and callback typedefs: `sdp_list_*`, `sdp_list_func_t`, `sdp_free_func_t`, `sdp_comp_func_t`.

### `sources/base-system/bluez/lib/bluetooth/uuid.c`

- Status: `OK`
- Implements generic Bluetooth UUID utilities for creation, comparison, string conversion/parsing, and little-endian export.
- - Base UUID constant and offsets: `bluetooth_base_uuid`, `BASE_UUID16_OFFSET`, `BASE_UUID32_OFFSET`.

### `sources/base-system/bluez/lib/bluetooth/uuid.h`

- Status: `OK`
- Declares Bluetooth UUID constants (profiles/services/characteristics) and generic UUID manipulation API (`bt_uuid_t` + utility functions).
- - Extensive string and numeric UUID macros for classic profiles, GATT services/chars/descriptors, LE Audio, mesh, telephony/media/gaming/call control domains.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
