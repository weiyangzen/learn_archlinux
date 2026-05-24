# Research: sources/base-system/bluez/monitor/packet.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/bluez/monitor/packet.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/bluez/monitor/packet.c/chunk-a87eb62827b2-00001-of-00002_research.md` |
| 2 | 262144-474588 | `Docs/researches/chunks/sources/base-system/bluez/monitor/packet.c/chunk-a87eb62827b2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-a87eb62827b2-00001-of-00002`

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

### Chunk 2: `chunk-a87eb62827b2-00002-of-00002`

# Chunk Research: `sources/base-system/bluez/monitor/packet.c` (chunk-a87eb62827b2-00002-of-00002)

## Scope
- File: `sources/base-system/bluez/monitor/packet.c`
- Byte range analyzed: `262144..474588`
- Approximate line coverage: `10251..17916`
- Chunk characteristics:
  - Starts mid-`opcode_table[]` entry (`"Host Flow Control"` continuation)
  - Ends at file end (`packet_todo()` tail)
- Method: local slice inspection only; no web browsing and no analysis outside this chunk’s bytes.

## Visible APIs / Config / Data

### Public/non-static APIs defined in this chunk
- HCI/index/control stream entry points:
  - `packet_new_index`, `packet_del_index`, `packet_open_index`, `packet_close_index`, `packet_index_info`
  - `packet_vendor_diag`, `packet_system_note`, `packet_user_logging`
  - `packet_hci_command`, `packet_hci_event`, `packet_hci_acldata`, `packet_hci_scodata`, `packet_hci_isodata`
  - `packet_ctrl_open`, `packet_ctrl_close`, `packet_ctrl_command`, `packet_ctrl_event`
- Utility API:
  - `packet_latency_add(struct packet_latency *latency, struct timeval *delta)`
  - `packet_todo(void)`

### Key static tables and contracts introduced/continued
- `opcode_table[]` continuation through full HCI command decode metadata:
  - large OGF 3/4/5/6/8 coverage, including LE ISO and LE CS commands.
  - per-command contract includes parser callback and fixed/min size validation metadata.
- Vendor mapping helpers around `index_current`/fallback manufacturer:
  - `current_vendor_str`, `current_vendor_ocf`, `current_vendor_evt`, `current_vendor_evt_str`.
- Event decoder contracts:
  - `struct subevent_data` + `le_meta_event_table[]` for LE Meta Event subevents.
  - `struct event_data` + `event_table[]` for classic HCI events.
- Management protocol decode contracts:
  - `struct mgmt_data` + `mgmt_command_table[]` for mgmt commands + command-complete payload decoders.
  - `mgmt_event_table[]` for mgmt event decoders.
- Bitfield/name tables specific to this chunk:
  - LE extended advertising event bits (`ext_adv_report_evt_type`).
  - mgmt status/options/settings/adv flags/PHY/feature tables.
  - default system config TLV label table (`default_system_config_table`).

### Data/format structures used directly in this chunk
- HCI event payload structs: many `bt_hci_evt_*` and LE event payload types.
- Monitor/user transport framing:
  - `struct monitor_l2cap_hdr { uint16_t cid; uint16_t psm; }`.
- Mgmt TLV parsing integration:
  - `struct mgmt_tlv`, `struct mgmt_tlv_list` via loader/iterator/free helpers.

## Control Flow and Decoding Architecture

### 1) HCI command decode path
- `packet_hci_command`:
  - Validates `index`, header length, and packet max size.
  - Increments per-index frame counter.
  - Resolves opcode:
    - direct lookup in `opcode_table[]`
    - vendor OGF (`0x3f`) fallback via `current_vendor_ocf()`.
  - Prints command line and validates payload size against table contract:
    - fixed-size exact match or variable-size minimum.
  - Invokes `cmd_func` when available, else hexdump.

### 2) HCI event decode path
- `packet_hci_event`:
  - Validates index and event header.
  - Resolves event by `event_table[]`, prints event label.
  - Enforces payload-size contract and dispatches to event-specific decoder.
- Event dispatch layering:
  - `event_table[]` routes LE Meta (`0x3e`) to `le_meta_event_evt`.
  - `le_meta_event_evt` routes by subevent ID using `le_meta_event_table[]`.
  - `vendor_evt` builds dynamic vendor subevent descriptor from manufacturer-specific hooks.

### 3) ACL/SCO/ISO data path
- `packet_hci_acldata`:
  - Validates ACL header, derives handle/flags/dlen.
  - Adjusts pool selection to LE pool for LE-typed handle connections.
  - Enqueues TX frame timing when outbound.
  - Validates data length, optionally dumps, then hands to `l2cap_packet`.
- `packet_hci_scodata`:
  - Similar framing/validation, optional data hexdump.
- `packet_hci_isodata`:
  - Parses ISO header + optional timestamp field (via ISO flags).
  - Validates `dlen` and `slen` consistency.
  - Tracks TX queue timing and optional hexdump.

### 4) TX completion and latency accounting
- Completion event path:
  - `num_completed_packets_evt` loops handle/count pairs and calls `packet_dequeue_tx` per completed packet.
- `packet_dequeue_tx`:
  - pops frame from connection TX queue,
  - computes delta (`timersub`) and updates moving latency stats via `packet_latency_add`,
  - prints instantaneous throughput/latency summary,
  - calls `l2cap_dequeue_frame` to correlate upper-layer frames.

### 5) Control channel and mgmt protocol path
- Control socket lifecycle:
  - `packet_ctrl_open` parses cookie/format, optional version/revision/flags/identifier block for RAW/USER/MGMT.
  - `packet_ctrl_close` releases cookie mapping and prints format-specific close label.
- Control payload decoding:
  - `packet_ctrl_command` and `packet_ctrl_event` validate envelope, require `CTRL_MGMT` format, resolve opcode in mgmt tables, enforce size contract, then dispatch.
- Mgmt command/response decoding:
  - `mgmt_command_complete_evt` maps originating opcode via `mgmt_command_table[]`, prints command identity + status, then decodes response payload using command-specific `rsp_func`.
  - `mgmt_command_status_evt` prints command identity + status.

## Functional Areas Covered in this Chunk

### HCI event handling breadth
- Classic BR/EDR events: inquiry/connection/auth/key/QoS/AMP/etc.
- LE events: advertising (legacy + extended), connection updates, PHY update, PA sync/report, CIS/BIG/ISO, PAST, channel selection.
- LE CS (Channel Sounding) events:
  - remote capability / FAE / security enable complete.
  - config/procedure complete.
  - subevent results parsing (`print_cs_steps`, mode0..3 result decoding).

### Mgmt command support breadth
- Controller state/settings toggles (`powered`, `discoverable`, `privacy`, `PHY`, etc.).
- Pairing/key management commands and key material parsing.
- Discovery/advertising/extended advertising/adv monitor commands.
- Mesh receiver/send command parsing.
- Experimental features and default system config TLV parsing.
- `0x005B` “Send HCI command and wait for event” command parse/response hexdump.

### Mgmt event support breadth
- Command status/complete, controller/index lifecycle notifications.
- Device found/connected/disconnected/pairing/auth/key events.
- Adv monitor and mesh device events.
- Controller suspend/resume and extended info change notifications.

## Dependencies Observed in this Chunk

### Internal decode/cross-module dependencies (called but defined elsewhere)
- Rendering/logging: `print_packet`, `print_field`, `print_text`, `print_indent`, color constants.
- Byte parsing/helpers: `get_le16/get_le24/get_le32/get_le64/get_u8/get_s8`, `util_iov_pull_*`, `packet_hexdump`.
- Bluetooth decoders/helpers: `packet_print_ad`, `print_eir`, `print_features`, `print_addr*`, `print_status`, `print_reason`, `print_handle*`, `print_le_phy`, etc.
- Connection/control state helpers: `assign_handle`, `release_handle`, `packet_get_conn_data`, `assign_ctrl`, `release_ctrl`, `get_format`, `get_pool`.
- L2CAP coupling: `l2cap_packet`, `l2cap_frame`, `l2cap_dequeue_frame`.
- Vendor/manufacturer hooks: `intel_vendor_*`, `broadcom_vendor_*`, `msft_vendor_*`, `vendor_event`, `broadcom_lm_diag`.
- Mgmt TLV helpers: `mgmt_tlv_list_load_from_buf`, `mgmt_tlv_list_foreach`, `mgmt_tlv_list_free`.

### Shared mutable state read/written here
- `index_list[index].frame` increments on HCI data/control paths.
- Per-index buffer pools (`acl/sco/le/iso`) tx counters updated by enqueue/dequeue.
- Manufacturer-specific decode depends on `index_current`, `index_list[index_current].manufacturer`, `msft_opcode`, and fallback manufacturer.

## Risks and Potential Issues (from visible code only)

1. Possible pointer-offset bug in LE CS subevent hex dump path
- In both:
  - `le_cs_subevent_result_evt`
  - `le_cs_subevent_result_continue_evt`
- Code prints:
  - `print_hex_field("Steps data: ", (const uint8_t *)evt->steps + head_size, size - head_size);`
- `evt->steps` already points to variable step payload start in a flexible-structure layout; adding `head_size` again appears to advance beyond valid start and can produce incorrect output or out-of-bounds read during printing.
- `print_cs_steps(evt->steps, size - head_size)` uses the expected pointer, reinforcing mismatch suspicion.

2. Variable-length payloads frequently trust embedded lengths without local upper-bound revalidation
- Example families: LE adv report loops, mgmt EIR/AD data decoding, pattern tables.
- Dispatch layer enforces min/fixed sizes, but many per-event decoders do not fully re-check that inner lengths stay within `size` before dereferencing variable sections.
- Malformed captures may cause misleading decode or overread risk depending on upstream capture integrity.

3. String formatting uses repeated `sprintf` into fixed buffers
- Patterns like `sprintf(handle_str + strlen(handle_str), ...)` rely on implicit length discipline.
- In normal data this is likely safe due bounded address text, but there is no explicit `snprintf` bound tracking in these append flows.

4. Decoder coverage intentionally incomplete
- Many entries in command/event tables have no function (`func == NULL`) and fall back to generic/unknown display.
- `packet_todo()` explicitly reports these gaps; operationally this is expected but reduces semantic decode completeness.

## Unresolved Cross-Chunk References

### References to earlier chunk (`00001`) needed for full reasoning
- Type definitions and globals used here but defined in chunk 1:
  - `struct opcode_data`, `struct packet_conn_data`, `struct packet_frame`, `struct packet_latency`, `index_list`, `index_current`, `fallback_manufacturer`, `filter_mask`, color constants.
- Helper functions/macros relied upon but not defined in this chunk:
  - `packet_get_conn_data`, `assign_handle`, `release_handle`, `get_pool`, `TV_MSEC`, `acl_handle`, `acl_flags`, `iso_flags_ts`, etc.

### References outside file/chunk needing external source context
- Vendor-specific decoder providers and capability tables:
  - Intel/Broadcom/Microsoft vendor command/event catalogs.
- Mgmt TLV list implementation and memory behavior.
- L2CAP queue/frame correlation internals for latency reporting.

## Notable Design Patterns
- Table-driven decode architecture with explicit size contracts (`fixed` vs minimum) provides centralized validation and extensibility.
- Vendor decode selection is dynamic per-index manufacturer identity plus Microsoft opcode/event-prefix special-casing.
- Control-plane mgmt decoding mirrors HCI decoding style: resolve opcode -> print identity -> validate size -> decode payload.

## Boundary Notes
- This chunk begins in the middle of `opcode_table[]`; command entries before the first visible partial line belong to chunk 1 context.
- This chunk reaches complete file termination, including:
  - final mgmt event table,
  - `packet_ctrl_command` / `packet_ctrl_event`,
  - `packet_todo()`.
