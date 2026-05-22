# Chunk Research: `sources/base-system/bluez/monitor/packet.c` (chunk-a87eb62827b2-00001-of-00002)

## Scope
- File: `sources/base-system/bluez/monitor/packet.c`
- Byte range analyzed: `0..262144` (262,144 bytes)
- Approximate line coverage in decoded slice: `1..10251` (chunk ends mid-line / mid-table)
- Method: local byte-slice inspection only; no out-of-range parsing

## Visible APIs / Config / Data

### External-facing API symbols visible in this chunk
- Connection/filter/output helpers:
  - `packet_get_conn_data(uint16_t handle)`
  - `packet_has_filter(unsigned long filter)`
  - `packet_set_filter(unsigned long filter)`
  - `packet_add_filter(unsigned long filter)`
  - `packet_del_filter(unsigned long filter)`
  - `packet_set_priority(const char *priority)`
  - `packet_select_index(uint16_t index)`
  - `packet_set_fallback_manufacturer(uint16_t manufacturer)`
  - `packet_set_msft_evt_prefix(const uint8_t *prefix, uint8_t len)`
- Formatting/decoding helpers exported for other monitor modules:
  - `packet_print_error`, `packet_print_codec_id`, `packet_print_io_capability`, `packet_print_io_authentication`
  - `packet_print_channel_map_lmp`, `packet_print_channel_map_ll`
  - `packet_print_company`, `packet_print_features_lmp`, `packet_print_features_ll`, `packet_print_features_ext_ll`, `packet_print_features_msft`
  - `packet_print_addr`, `packet_print_handle`, `packet_print_rssi`, `packet_print_ad`, `packet_hexdump`
- Main entry points for packet stream/control stream in this chunk:
  - `packet_control(...)` delegates directly to `control_message(...)`
  - `packet_monitor(...)` btsnoop opcode dispatcher
  - `packet_simulator(...)` PHY simulator entry

### Core static state and limits
- Global state:
  - `time_offset` (initially `-1`) used for relative timestamp mode.
  - `priority_level` defaulting to `BTSNOOP_PRIORITY_DEBUG`.
  - `filter_mask`, `index_filter`, `index_current`.
  - `fallback_manufacturer` defaulting to `COMPANY_ID_UNKNOWN`.
- Limits:
  - `MAX_CTRL=64` control-socket cookie slots.
  - `MAX_INDEX=16` HCI index slots.
  - `MAX_CONN=16` connection tracking slots.
- Control/index tracking structs:
  - `struct ctrl_data { used, cookie, format, name[20] }`.
  - `struct index_buf_pool { total, tx }`.
  - `struct index_data { type, bdaddr, manufacturer, msft_opcode, msft_evt_prefix[8], msft_evt_len, frame, acl/sco/le/iso pools }`.

### Protocol/decoder data tables in-scope
- Dense mapping tables for:
  - HCI error/status strings (`error2str_table`).
  - Bitfields for packet types, features, events, LE states, PHY properties, CS capabilities, etc.
  - EIR/AD type constants (`BT_EIR_*`) and per-type decode logic.
- Manufacturer/company IDs in this chunk include Intel/Broadcom/Qualcomm/MediaTek/Apple/Realtek/Linux and fallback unknown.
- `service_data_decoders[]` maps UUID-based service data decoders (`0x1851`, `0x1852`, `0x1856`).

### Command metadata model (partially visible)
- `struct opcode_data` defines command/rsp decode contract:
  - `opcode`, command-bit index, string label, command parser callback and size contract (`cmd_size`, `cmd_fixed`), optional response parser callback and size contract (`rsp_size`, `rsp_fixed`).
- `opcode_table[]` begins in this chunk and is partially populated through a subset of OGF 1/2/3 entries before chunk cut-off.

## Control Flow and Behavior

### 1) Connection/control slot lifecycle
- `assign_ctrl`/`release_ctrl`/`get_format` implement cookie-indexed control stream metadata store (`ctrl_list`) with first-free linear scan.
- Connection lifecycle:
  - `assign_handle(...)` reuses existing handle slot via `release_handle(handle)` first, otherwise first empty slot.
  - populates `src` via `hci_devba(index, ...)`, stores connection type/index/handle, and chooses destination from explicit `dst` or parent link (`lookup_parent`).
  - resolves destination identity/OUI via `keys_resolve_identity` and `hwdb_get_company` depending on address type.
- `release_handle(...)` invokes optional per-connection destroy callback, prints outstanding unacked TX frames, updates per-index pool accounting, destroys queues, zeroes slot, sets sentinel `handle=0xffff`.

### 2) Display-line assembly path
- `print_packet(...)` synthesizes one output line with optional:
  - channel tag or frame number;
  - index label (`[hciN]`) based on filter;
  - date/time/offset timestamp segments;
  - PID/comm origin via `/proc/<pid>/comm` (`cred_pid`);
  - bounded text body with column-aware truncation and optional trailing `extra` annotation.
- Output styling is controlled by numerous `COLOR_*` macros and `use_color()` checks.

### 3) Packet dispatch front door (`packet_monitor`)
- Validates index range (except `HCI_DEV_NONE`) and initializes `time_offset` on first timestamp.
- Switches on btsnoop opcode and dispatches to specialized decoders:
  - index lifecycle (`NEW_INDEX`, `DEL_INDEX`, `OPEN_INDEX`, `CLOSE_INDEX`, `INDEX_INFO`),
  - HCI transport classes (`COMMAND_PKT`, `EVENT_PKT`, `ACL`, `SCO`, `ISO` tx/rx),
  - vendor/system/user/control channels.
- Maintains per-index manufacturer and derived Microsoft opcode (`get_msft_opcode`) during index info updates.
- Unknown opcode path prints an error-labeled packet plus hexdump.

### 4) Data decoders visible in this chunk
- EIR/AD parser (`print_eir`) performs length-safe field walking and targeted decoding for many types (flags, UUID lists, names, class, UUID service data, transport discovery, mesh, CSIP RSI, manufacturer data, etc.).
- Manufacturer payload parser has Apple-specific handling including iBeacon record interpretation.
- Mesh/BAP-related decoders parse layered variable-length payloads using `struct iovec` and `util_iov_pull*` guards.

## Dependencies (In-chunk usage)

### Internal project headers/modules
- Bluetooth stack headers: `bluetooth.h`, `uuid.h`, `hci.h`, `hci_lib.h`, `mgmt.h`.
- Shared BlueZ utilities: `util.h`, `btsnoop.h`, `queue.h`, `bap-debug.h`, shared `mgmt.h`.
- Monitor-local collaborators: `display.h`, `bt.h`, `ll.h`, `hwdb.h`, `keys.h`, `packet.h`, `l2cap.h`, `control.h`, `vendor.h`, `msft.h`, `intel.h`, `broadcom.h`.

### Important external calls referenced
- Data and lookup helpers: `hwdb_get_company`, `hwdb_get_vendor_model`, `keys_resolve_identity`, `bt_uuid*_to_str`, `bt_compidtostr`.
- Queue and iov safety primitives: `queue_*`, `util_iov_pull*`.
- Decoder handoff points: `packet_hci_command`, `packet_hci_event`, `packet_hci_acldata`, `packet_hci_scodata`, `packet_hci_isodata`, `packet_ctrl_*`, `control_message`, `ll_packet`, vendor/msft/intel/broadcom hooks.

## Risks and Notable Issues (from visible chunk only)

1. Potential leaked per-connection random-type string
- `assign_handle` assigns `conn->dst_rtype = strdup(...)` for random address kinds.
- `release_handle` resets the struct with `memset` but does not free `dst_rtype` in the visible implementation.
- If `packet_conn_data.destroy` does not consistently free it for all paths, repeated handle churn may leak memory.

2. Truncation on command table boundary in this chunk
- `opcode_table[]` is cut at byte boundary; this chunk alone cannot validate full table closure/sentinel integrity.
- Any chunk-local reasoning about command coverage must be treated as partial.

3. Fixed-size state pools can silently drop tracking
- `MAX_CONN=16`, `MAX_INDEX=16`, `MAX_CTRL=64` are hard limits with first-free scans; overflow path generally returns/ignores.
- In high-volume traces this can reduce fidelity (missing connection mapping, incomplete control metadata).

4. Parsing robustness depends on downstream size checks
- Many command decoders cast raw `data` to struct pointers directly.
- Safety appears to rely on higher-level size-contract checks (`opcode_table` size metadata and dispatcher logic), but full enforcement is outside this chunk boundary.

## Unresolved Cross-Chunk References

### Items declared/used here but defined or completed after byte 262144
- `opcode_table[]` continuation and completion (chunk ends mid-entry; starts at line ~9961 and continues past ~10251).
- The command/event dispatchers that consume `opcode_table` and enforce `cmd_size/rsp_size` contracts (`packet_hci_command`, `packet_hci_event`, vendor event path) are outside this chunk.
- Additional HCI command decoder functions referenced by `opcode_table` beyond this slice.
- Event/meta-event tables and mgmt control tables are largely beyond this chunk; only references are visible.

### Cross-chunk verification needed in chunk 2
- Confirm whether `packet_conn_data.destroy` or other teardown paths free `dst_rtype`.
- Confirm full `opcode_table` termination/sentinel and whether duplicate/overridden vendor entries are handled safely.
- Confirm final bounds-check policy before calling command/rsp decoder callbacks.

## Line Anchors (for this chunk)
- State structs/constants and slot management: around lines `120..371`.
- Public filter/priority/index setters: around lines `396..459`.
- Output formatter core (`print_packet`): around lines `479..642`.
- EIR constants and parser: around lines `3376..4333`.
- Monitor dispatcher (`packet_monitor`): around lines `4459..4597`.
- Opcode metadata model and partial command table: around lines `9949..10251+` (continues into next chunk).

## Chunk Boundary Notes
- Exact chunk end falls in source line ~`10251`, inside `opcode_table` (entry beginning `0x0c31` continues).
- No attempt was made to infer or summarize beyond byte `262144`.
